export const meta = {
  name: 'engineering-judgement',
  description: 'Evaluate the engineering of one or more products and write the Methodology, Facts and Health pages',
  phases: [
    { title: 'Prepare', detail: 'manifest, fixed rules, metrics and caveats' },
    { title: 'Per product', detail: 'facts, evaluators and verifiers for each product' },
    { title: 'Judge', detail: 'facts page, anonymizing in comparative mode, judges' },
    { title: 'Synthesize', detail: 'health page with its integrity critic, then the methodology page' },
    { title: 'Check pages', detail: 'a source checker on every page, then dispositions' },
    { title: 'Render', detail: 'fresh render and check_run' },
  ],
}

const A = args || {}
for (const key of ['run', 'root', 'skill', 'present', 'products', 'mode', 'prompts']) {
  if (A[key] === undefined) throw new Error(`args.${key} is required`)
}
if (typeof A.install !== 'boolean') {
  throw new Error('args.install must be true or false: ask the user before installing dependencies')
}
const P = A.prompts
const STEMS = ['shared-rules', 'facts-collector', 'eval-architecture', 'eval-verification', 'eval-design',
  'verifier', 'verifier-design', 'judge-engineering', 'judge-design', 'synthesis', 'integrity-critic',
  'source-checker']
const missing = STEMS.filter((s) => typeof P[s] !== 'string' || !P[s].trim())
if (missing.length) {
  throw new Error(`args.prompts is missing ${missing.join(', ')}: pass the text of each ` +
    'references/prompts/<name>.md under <name>')
}
if (!Array.isArray(A.products) || !A.products.length ||
  A.products.some((p) => !p.name || !Array.isArray(p.repos) || !p.repos.length)) {
  throw new Error('args.products must be a list of {name, repos: [repo, ...]}')
}
const N = A.products.length
const solo = N <= 2
if (A.mode !== (solo ? 'solo' : 'comparative')) {
  throw new Error(`args.mode must be "${solo ? 'solo' : 'comparative'}" for ${N} products`)
}

const M = A.models || {}
const sameModel = !M.producer || !M.checker || M.producer === M.checker
const PAGES = ['methodology', 'facts', 'health']
const RUN = A.run
const SKILL = A.skill
const BASE = {
  RUN, ROOT: A.root, SKILL, N: String(N), PRODUCTS: A.products.map((p) => p.name).join(', '),
  SECONDS: String(A.timeout_seconds || 900), 'INSTALL: approved | not approved': A.install ? 'approved' : 'not approved',
}
const DONE = {
  ok: { type: 'boolean' },
  problem: { type: 'string', description: 'why an output could not be written; empty when ok' },
}

function fill(text, vars) {
  return Object.entries(vars).reduce((t, [k, v]) => t.split(`<${k}>`).join(v), text)
}

function forProduct(p) {
  return { ...BASE, PRODUCT: p.name, REPOS: p.repos.join(', ') }
}

const failures = []

async function run(prompt, { label, phase, model, effort = 'high', extra = {} }) {
  const schema = {
    type: 'object',
    properties: { ...DONE, ...extra },
    required: ['ok', 'problem', ...Object.keys(extra)],
  }
  const r = await agent(prompt, { label, phase, schema, effort, ...(model ? { model } : {}) })
  if (!r || !r.ok) {
    const why = r ? r.problem : 'the agent stopped'
    log(`${label} failed: ${why}`)
    failures.push(label)
    throw new Error(`${label} failed: ${why}`)
  }
  return r
}

function need(results, names) {
  const failed = names.filter((_, i) => results[i] === null)
  if (failed.length) {
    throw new Error(`stopped: failed for ${failed.join(', ')} (stages: ${failures.join(', ')}). Rerun those stages alone.`)
  }
  return results
}

function stage(stem, saveAs, vars, { note = '', model, phase, label = saveAs, extra } = {}) {
  const text = fill(P[stem], vars)
  const usesShared = text.includes('<SHARED RULES>')
  const shared = usesShared
    ? `\n\n===== SHARED RULES (prompts/shared-rules.md) =====\n${fill(P['shared-rules'], vars)}`
    : ''
  const caveats = usesShared || text.includes('<METRIC CAVEATS>')
  const prompt = [
    `You run one stage of an engineering-judgement run, in ${A.mode} mode, as a fresh session.`,
    note,
    `Follow the prompt in the stage file below${solo ? ', changed by its "Solo mode" section if it has one' : ''}.`,
    usesShared && 'Paste the shared rules block below where the prompt says <SHARED RULES>.',
    caveats && `Use the text of ${RUN}/metrics/caveats.md for <METRIC CAVEATS>.`,
    'Fill every other placeholder it still has, taking anything it points to in another prompt file (such as',
    `<DIMENSIONS>) from ${SKILL}/references/prompts/. Save the filled prompt you will follow to`,
    `${RUN}/prompts/${saveAs}.md, then do the task.`,
    'Write only the outputs the stage file names. Return ok true when they are written, or ok false with the problem.',
    `\n===== STAGE FILE (prompts/${stem}.md) =====\n${text}${shared}`,
  ].filter(Boolean).join('\n')
  return run(prompt, { label, phase, model, extra })
}

function block(text, marker, lang) {
  const at = text.indexOf(marker)
  const open = at < 0 ? -1 : text.indexOf('```' + lang + '\n', at)
  if (open < 0) throw new Error(`no ${lang} block after "${marker}" in the judge prompts`)
  const start = open + lang.length + 4
  return text.slice(start, text.indexOf('\n```', start))
}

function dimensions(stem) {
  return P[stem].split('## Dimensions')[1].split('\n## ')[0]
    .split('\n').filter((l) => l.startsWith('|')).join('\n')
}

// Comparative judges get a prompt with no run-folder path, so they cannot open the named reports.
function blindJudge(pass, n, dir) {
  const eng = pass === 'engineering'
  const stem = eng ? 'judge-engineering' : 'judge-design'
  const weighting = eng
    ? P[stem].split('## Weightings')[1].split('\n').find((l) => l.startsWith(`${n}. `)).slice(3)
    : ''
  const dims = eng ? `${dimensions('eval-architecture')}\n\n${dimensions('eval-verification')}` : dimensions('eval-design')
  const id = eng ? `engineering-${n}` : 'design-1'
  const text = fill(block(P[stem], '## Prompt (comparative mode)', 'text'), {
    N: String(N), LAST: String.fromCharCode(64 + N), 'JUDGE DIR': dir, n: String(n),
    WEIGHTING: weighting, DIMENSIONS: dims,
  })
  const json = block(P[stem], 'Closing json block:', 'json').split('engineering-<n>').join(id)
  const sent = `${text}\n\nClosing json block:\n${json}`
  const prompt = [
    `Before anything else, save the text between the two PROMPT lines, exactly, to ${dir}/prompt.md.`,
    'Then do what it says. Return ok true when your output file is written, or ok false with the problem.',
    '----- PROMPT -----', sent, '----- PROMPT -----',
  ].join('\n')
  return run(prompt, { label: `${pass} judge ${n}`, phase: 'Judge', model: M.checker })
}

async function anonymize(fix) {
  const terms = `${RUN}/private/extra-terms.tsv`
  return run([
    `Do stage 9 (anonymize) of ${SKILL}/references/stages.md for the run folder ${RUN}.`,
    fix
      ? `0. A fresh checker found product-identifying fragments listed in ${fix}. Add each to ${terms}.`
      : `0. Write ${terms} (product<TAB>term per line): for each product, its org or owner names, package scopes,` +
        '\n   domains, display names and default branch names, taken from the reports and the manifest.',
    '1. Pick a random seed, for example `python3 -c "import secrets; print(secrets.token_hex(8))"`.',
    `2. Delete ${RUN}/judging/bundle/ if it exists, then run python3 ${SKILL}/scripts/anonymize.py --manifest`,
    `   ${RUN}/MANIFEST.tsv --in ${RUN}/reports --out ${RUN}/judging/bundle --map ${RUN}/private/alias-map.json`,
    `   --seed <seed> --mask ${A.root} --extra-terms ${terms}`,
    '3. If it exits 1, add each leaking fragment it lists to that extra-terms file (product<TAB>term, or a bare',
    `   term to check only), delete ${RUN}/judging/bundle/ and run it again, until it exits 0. Never edit the bundle.`,
  ].join('\n'), { label: fix ? 'anonymize again' : 'anonymize', phase: 'Judge' })
}

async function judgeBlind() {
  await anonymize()
  for (let n = 1; ; n++) {
    const out = `${RUN}/checks/bundle--check-${n}.md`
    const c = await run([
      `You check a blind-judging bundle as a fresh session. Read only ${RUN}/judging/bundle/ and nothing else in`,
      `${RUN}. Products appear as letters. List every fragment that could tell a reader which real product a`,
      'letter is: an org, owner, package scope, domain, brand or repo name, a distinctive URL or branch name.',
      `Write ${out}: the files you read, then each fragment with its file and line, or "none found".`,
      'Return leaked true if you listed any fragment.',
    ].join('\n'), {
      label: `bundle check ${n}`, phase: 'Judge', model: M.checker, extra: { leaked: { type: 'boolean' } },
    })
    if (!c.leaked) break
    if (n === 2) {
      log(`the bundle still names products after two checks: see ${out}`)
      throw new Error(`the bundle still names products: see ${out}`)
    }
    await anonymize(out)
  }
  const dir = { type: 'string' }
  const d = await run([
    'Make three new folders outside the run folder with `mktemp -d`. Copy',
    `${RUN}/judging/bundle/engineering to <first>/bundle and <second>/bundle, and`,
    `${RUN}/judging/bundle/design to <third>/bundle. Return the three folders.`,
  ].join('\n'), {
    label: 'judge folders', phase: 'Judge', effort: 'low',
    extra: { engineering_1: dir, engineering_2: dir, design_1: dir },
  })
  need(await parallel([
    () => blindJudge('engineering', 1, d.engineering_1),
    () => blindJudge('engineering', 2, d.engineering_2),
    () => blindJudge('design', 1, d.design_1),
  ]), ['engineering judge 1', 'engineering judge 2', 'design judge 1'])
  await run([
    `Copy each judge's output into ${RUN}/judging/scores/ and its prompt into ${RUN}/prompts/:`,
    `- ${d.engineering_1}/engineering-judge-1.md, and ${d.engineering_1}/prompt.md as judge-engineering--1.md`,
    `- ${d.engineering_2}/engineering-judge-2.md, and ${d.engineering_2}/prompt.md as judge-engineering--2.md`,
    `- ${d.design_1}/design-judge-1.md, and ${d.design_1}/prompt.md as judge-design--1.md`,
    'Copy only those files. Then delete the three folders. If any file is missing, return ok false and name it.',
  ].join('\n'), { label: 'collect judge files', phase: 'Judge', effort: 'low' })
}

function judgeSolo() {
  const judges = [['judge-engineering', 1], ['judge-engineering', 2], ['judge-design', 1]]
  return parallel(judges.map(([stem, n]) => () => stage(stem, `${stem}--${n}`, { ...BASE, n: String(n) }, {
    note: stem === 'judge-engineering' ? `You are engineering judge ${n}: use weighting ${n}.` : '',
    model: M.checker, phase: 'Judge',
  }))).then((r) => need(r, judges.map(([stem, n]) => `${stem} ${n}`)))
}

const AUTHOR = {
  methodology: 'templates/methodology.plan.md',
  facts: 'prompts/facts-collector.md (Part 2)',
  health: 'prompts/synthesis.md',
}

function applyFindings(page, findings, label, phase) {
  const after = {
    facts: `If a facts cell changes, update ${RUN}/scoring/rows.json to match and rerun the score.py command ` +
      'in the facts-collector Part 2 prompt, then paste the new score tables.',
    health: `Scores stay as computed. If a matrix number was copied wrong, fix ${RUN}/scoring/matrices.json, ` +
      'rerun scorecard.py as the synthesis prompt says, and paste the new table verbatim.',
    methodology: 'The page still states no result.',
  }[page]
  return run([
    `You are the author of the ${page} page of an engineering-judgement run, in a fresh session. The page is`,
    `${RUN}/pages/${page}/plan.md, written under ${SKILL}/references/${AUTHOR[page]} and`,
    `${SKILL}/references/pages.md. A checker wrote findings to ${findings}.`,
    'Verify each finding against the sources yourself and apply it on its merits, in either direction: a',
    'correct, sourced claim that favours a product stays. Under "## Dispositions" in the findings file, record',
    'each finding as applied, or rejected with a reason. Then check that each applied fix landed.',
    `Edit only the page, the Dispositions section and the files named here. ${after}`,
    'Return substantial_rewrite true if you changed a number, a score, a rank, or the direction of a claim.',
  ].join('\n'), { label, phase, model: M.producer, extra: { substantial_rewrite: { type: 'boolean' } } })
}

async function health() {
  await stage('synthesis', 'synthesis--health', BASE, { phase: 'Synthesize', model: M.producer })
  await stage('integrity-critic', 'integrity-critic--health', BASE, { phase: 'Synthesize', model: M.checker })
  await applyFindings('health', `${RUN}/checks/health--integrity.md`, 'integrity dispositions', 'Synthesize')
}

function methodology() {
  const models = sameModel
    ? `one model (${M.producer || M.checker || 'the session model'}) for every stage; fresh sessions that never ` +
      'see the producer\'s reasoning are the minimum here, and the page must say so, giving each checker\'s model as ' +
      '"same model family, fresh session"'
    : `producers (facts collector, evaluators, synthesis, page authors): ${M.producer}; checkers (verifiers, ` +
      `judges, integrity critic, source checkers): ${M.checker}`
  return run([
    `Write the Methodology page of the engineering-judgement run in ${RUN} (stage 13 in`,
    `${SKILL}/references/stages.md), in a fresh session. Copy ${SKILL}/references/templates/methodology.plan.md`,
    `to ${RUN}/pages/methodology/plan.md and fill it by ${SKILL}/references/pages.md, from ${RUN}/MANIFEST.tsv,`,
    `${RUN}/aggregation.md, ${RUN}/prompts/ and the facts below. It states no result: do not read reports, judge`,
    'files, scoring files or the other pages.',
    `- Mode: ${A.mode}, ${N} products: ${BASE.PRODUCTS}.`,
    '- Tool: Claude Code. Every stage ran as a fresh subagent session from the reference workflow',
    '  workflows/claude-code.js; per-product stages ran in parallel.',
    `- Models: ${models}. Every model stage used high reasoning effort.`,
    `- Dependencies installed: ${A.install ? 'yes' : 'no'}. Hard timeout per command: ${BASE.SECONDS} seconds.`,
    solo
      ? '- Judges read the named reports, with no code, metrics files or other judge output.'
      : '- Each judge worked in its own temp folder outside the run folder holding only its copy of the bundle.',
    '- Every page gets a source checker before handoff, and another after any substantial rewrite.',
  ].join('\n'), { label: 'methodology page', phase: 'Synthesize', model: M.producer })
}

async function review(page) {
  for (let n = 1; n <= 3; n++) {
    await stage('source-checker', `source-checker--${page}-${n}`, { ...BASE, page, n: String(n) }, {
      model: M.checker, phase: 'Check pages', label: `source check ${page} ${n}`,
    })
    const r = await applyFindings(page, `${RUN}/checks/${page}--check-${n}.md`, `dispositions ${page} ${n}`,
      'Check pages')
    if (!r.substantial_rewrite) return
  }
  throw new Error(`pages/${page} was rewritten again after its third source check; check it once more by hand`)
}

phase('Prepare')
await run([
  `Prepare the run folder ${RUN} (stages 1 to 4 in ${SKILL}/references/stages.md). The code is cloned under`,
  `${A.root}/<product>/<repo>. Products: ${A.products.map((p) => `${p.name} (${p.repos.join(', ')})`).join('; ')}.`,
  `1. python3 ${SKILL}/scripts/manifest.py ${A.root} --out ${RUN}/MANIFEST.tsv. If it does not list exactly`,
  '   these products and repos, stop.',
  `2. python3 ${SKILL}/scripts/scorecard.py init-rules ${RUN}. If it refuses, stop and give its message.`,
  `3. python3 ${SKILL}/scripts/metrics.py ${A.root} --manifest ${RUN}/MANIFEST.tsv --out ${RUN}/metrics` +
    (A.gh_repo_prefix ? ` --gh-repo-prefix ${A.gh_repo_prefix}` : ''),
  `   and python3 ${SKILL}/scripts/typesafety.py --manifest ${RUN}/MANIFEST.tsv --root ${A.root}` +
    ` --out ${RUN}/metrics/typesafety.json`,
  `4. Read ${RUN}/metrics/metrics-summary.md and write ${RUN}/metrics/caveats.md: per product, where the`,
  '   numbers will mislead (unusual branches, docs counted as markup, giant fixture files, CI outside the code',
  '   host). Facts only: no quality judgement and no people.',
  'Never write inside the target repos.',
].join('\n'), { label: 'prepare', phase: 'Prepare', model: M.producer })

phase('Per product')
const each = (model, label) => ({ model, label, phase: 'Per product' })
need(await pipeline(A.products,
  (_, p) => stage('facts-collector', `facts-collector--${p.name}`, forProduct(p), {
    ...each(M.producer, `facts ${p.name}`), note: `Run Part 1 only, for product "${p.name}".`,
  }),
  (_, p) => parallel(['eval-architecture', 'eval-verification', 'eval-design'].map((stem) => () =>
    stage(stem, `${stem}--${p.name}`, forProduct(p), each(M.producer, `${stem} ${p.name}`))))
    .then((r) => need(r, ['architecture', 'verification', 'design'].map((s) => `${s} evaluator ${p.name}`))),
  (_, p) => stage('verifier', `verifier--${p.name}`, forProduct(p), each(M.checker, `verifier ${p.name}`)),
  (_, p) => stage('verifier-design', `verifier-design--${p.name}`, forProduct(p),
    each(M.checker, `design verifier ${p.name}`)),
), A.products.map((p) => p.name))

phase('Judge')
need(await parallel([
  () => stage('facts-collector', 'facts-collector--part-2', BASE, {
    model: M.producer, phase: 'Judge', label: 'facts page', note: 'Run Part 2 only, once, for every product.',
  }),
  () => (solo ? judgeSolo() : judgeBlind()),
]), ['facts page', 'judging'])

phase('Synthesize')
await health()
await methodology()

phase('Check pages')
need(await parallel(PAGES.map((page) => () => review(page))), PAGES)

phase('Render')
const result = await run([
  `Render the three pages of the run folder ${RUN} and validate it (stage 15 in ${SKILL}/references/stages.md).`,
  'For each page in methodology, facts, health:',
  `- node ${A.present}/renderer/render.mjs ${RUN}/pages/<page>/plan.md --out ${RUN}/pages/<page>/index.html --fresh`,
  `- replace the "source" path in the page with plan.md, using the command in ${SKILL}/references/pages.md`,
  `- node ${A.present}/renderer/check.mjs ${RUN}/pages/<page>/index.html`,
  'Do not edit any plan.md. Then run',
  `python3 ${SKILL}/scripts/check_run.py ${RUN}${A.terms ? ` --terms ${A.terms}` : ''}`,
  'and return its exit code and its full output, followed by any renderer warning or check.mjs failure.',
  'ok is true when every command ran, whatever it printed.',
].join('\n'), {
  label: 'render and check', phase: 'Render', model: M.producer, effort: 'low',
  extra: { exit_code: { type: 'integer' }, output: { type: 'string' } },
})
log(result.output)
return { check_run_exit_code: result.exit_code, check_run_output: result.output }
