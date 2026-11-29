// Trigger evals: does engineering-judgement fire on the right requests and stay quiet on near misses.
// Adapted from local-visual-plan's evals/run.mjs (MIT). Zero dependencies; needs the `claude` CLI.
// usage: node evals/run.mjs [--model haiku] [--runs 3] [--max-turns 4] [--cases substr] [--split s] [--keep] [--dry-run]
import { readFileSync, mkdirSync, mkdtempSync, rmSync, cpSync, copyFileSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { tmpdir, homedir } from "node:os";
import { spawnSync } from "node:child_process";

const HERE = dirname(fileURLToPath(import.meta.url));
const SKILL = "engineering-judgement";
const SKILL_SRC = join(HERE, "..", "skills", SKILL);
const CASES = join(HERE, "cases", "triggers.json");

const opts = { model: "sonnet", runs: 3, maxTurns: 4, cases: null, split: null, keep: false, dryRun: false };
const temps = [];
const cleanup = () => { if (!opts.keep) for (const d of temps.splice(0)) rmSync(d, { recursive: true, force: true }); };
const flags = { "--model": "model", "--runs": "runs", "--max-turns": "maxTurns", "--cases": "cases", "--split": "split" };
const argv = process.argv.slice(2);
for (let i = 0; i < argv.length; i++) {
  if (argv[i] === "--keep") opts.keep = true;
  else if (argv[i] === "--dry-run") opts.dryRun = true;
  else if (flags[argv[i]] && argv[i + 1] !== undefined) opts[flags[argv[i]]] = argv[++i];
  else die(`unknown or incomplete option: ${argv[i]}`);
}
opts.runs = Number(opts.runs);
opts.maxTurns = Number(opts.maxTurns);

function die(msg) {
  cleanup();
  console.error(`error: ${msg}`);
  process.exit(1);
}

let cases = JSON.parse(readFileSync(CASES, "utf8")).triggers;
cases.forEach((c, i) => {
  const ok = typeof c.id === "string" && typeof c.query === "string" && (c.expect_skill === null || c.expect_skill === SKILL);
  if (!ok) die(`triggers[${i}] needs id, query and expect_skill of "${SKILL}" or null`);
});
if (opts.cases) cases = cases.filter((c) => c.id.includes(opts.cases));
if (opts.split) cases = cases.filter((c) => c.split === opts.split);
if (!cases.length) die("no cases selected");

if (opts.dryRun) {
  for (const c of cases) console.log(`${c.id}  expect=${c.expect_skill ?? "null"}  split=${c.split ?? "-"}  ${JSON.stringify(c.query)}`);
  console.log(`\n${cases.length} cases x ${opts.runs} runs on ${opts.model}. Dry run: nothing executed.`);
  process.exit(0);
}

if (spawnSync("claude", ["--version"]).error) die("the `claude` CLI is not on PATH");

for (const sig of ["SIGINT", "SIGTERM"]) process.on(sig, () => { cleanup(); process.exit(130); });

const srcCfg = process.env.CLAUDE_CONFIG_DIR || join(homedir(), ".claude");

function makeDir(prefix) {
  const d = mkdtempSync(join(tmpdir(), prefix));
  temps.push(d);
  return d;
}

function fired(query, configDir) {
  const ws = makeDir("ej-eval-ws-");
  cpSync(SKILL_SRC, join(ws, ".claude", "skills", SKILL), { recursive: true });
  const r = spawnSync("claude", [
    "-p", query, "--model", opts.model, "--output-format", "stream-json", "--verbose",
    "--max-turns", String(opts.maxTurns), "--dangerously-skip-permissions",
  ], { cwd: ws, encoding: "utf8", maxBuffer: 256 * 1024 * 1024, env: { ...process.env, CLAUDE_CONFIG_DIR: configDir, BROWSER: "true" } });
  if (!opts.keep) rmSync(ws, { recursive: true, force: true });
  const events = (r.stdout || "").split("\n").flatMap((l) => { try { return [JSON.parse(l)]; } catch { return []; } });
  const result = events.find((e) => e.type === "result");
  if (!result) die(`no result event from claude (exit ${r.status}): ${(r.stderr || r.stdout || "").slice(0, 400)}`);
  if (result.is_error && result.subtype !== "error_max_turns") die(`claude failed: ${String(result.result).slice(0, 400)}`);
  cost += result.total_cost_usd || 0;
  return events.some((e) => e.type === "assistant" && (e.message?.content ?? []).some(
    (b) => b.type === "tool_use" && b.name === "Skill" && b.input?.skill === SKILL));
}

let cost = 0;
let failed = 0;
try {
  const configDir = makeDir("ej-eval-cfg-");
  for (const f of [".credentials.json", "settings.json"]) {
    if (existsSync(join(srcCfg, f))) copyFileSync(join(srcCfg, f), join(configDir, f));
  }
  console.log(`model: ${opts.model}  runs/case: ${opts.runs}  cases: ${cases.length}`);
  for (const c of cases) {
    let hits = 0;
    for (let i = 0; i < opts.runs; i++) hits += fired(c.query, configDir) ? 1 : 0;
    const positive = c.expect_skill !== null;
    const ok = positive ? hits >= opts.runs * 2 / 3 : hits === 0;
    if (!ok) failed++;
    console.log(`${ok ? "PASS" : "FAIL"}  ${c.id}  [${positive ? "should fire" : "must not fire"}]  fired ${hits}/${opts.runs}`);
  }
} finally {
  cleanup();
}
console.log(`\n${cases.length - failed} passed, ${failed} failed, spend $${cost.toFixed(4)}`);
process.exit(failed ? 1 : 0);
