// Runs workflows/claude-code.js against stub agent, parallel, pipeline, phase and log, in one mode.
// usage: node tests/workflow_harness.mjs <comparative | solo>  -> prints a JSON summary of the agent calls
import { readFileSync, readdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const SKILL = join(dirname(fileURLToPath(import.meta.url)), "..", "skills", "engineering-judgement");
const PROMPTS = join(SKILL, "references", "prompts");
const mode = process.argv[2];
const products = mode === "solo"
  ? [{ name: "ledgerly", repos: ["api", "web"] }]
  : [{ name: "ledgerly", repos: ["api", "web"] }, { name: "tallyhub", repos: ["app"] },
     { name: "parcelpoint", repos: ["service"] }];
const args = {
  run: "/runs/r1", root: "/code", skill: "/skills/ej", present: "/skills/present", products, mode, install: false,
  prompts: Object.fromEntries(readdirSync(PROMPTS)
    .map((f) => [f.replace(/\.md$/, ""), readFileSync(join(PROMPTS, f), "utf8")])),
  models: { producer: "model-p", checker: "model-c" },
};

const calls = [];
let tmp = 0;
async function agent(prompt, opts) {
  calls.push({ label: opts.label, prompt });
  const out = { ok: true, problem: "" };
  for (const [key, spec] of Object.entries(opts.schema.properties)) {
    if (key in out) continue;
    out[key] = spec.type === "string" ? `/judge-tmp/${++tmp}` : spec.type === "boolean" ? false : 0;
  }
  if (opts.label === "render and check") out.output = "run check passed";
  if (opts.label.startsWith("bundle check ")) out.leaked = Number(opts.label.slice(13)) <= Number(process.env.BUNDLE_LEAKS || 0);
  return out;
}
const settle = async (f) => { try { return await f(); } catch { return null; } };
const parallel = (thunks) => Promise.all(thunks.map(settle));
const pipeline = (items, ...stages) => Promise.all(items.map((item) => settle(async () => {
  let prev = item;
  for (const s of stages) prev = await s(prev, item);
  return prev;
})));

const body = readFileSync(join(SKILL, "workflows", "claude-code.js"), "utf8")
  .replace("export const meta", "const meta");
const AsyncFunction = (async () => {}).constructor;
const logs = [];
let result, error;
try {
  result = await new AsyncFunction("args", "agent", "parallel", "pipeline", "phase", "log", body)(
    args, agent, parallel, pipeline, () => {}, (m) => logs.push(m));
} catch (e) {
  error = e.message;
}

console.log(JSON.stringify({ args: { run: args.run, root: args.root, skill: args.skill }, result, error, logs,
  calls: calls.map((c) => ({ label: c.label, prompt: c.prompt })) }));
