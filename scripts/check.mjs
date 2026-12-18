#!/usr/bin/env node
// scripts/check.mjs — JMA's finish line (`make check`). Zero dependencies, offline, deterministic.
// data/jma.json is the ONLY source of truth for JMA; every published surface copies from it.
// Usage: node scripts/check.mjs            → check the data + the generated README block
//        node scripts/check.mjs --write    → regenerate the README references block
//        node scripts/check.mjs --selftest → plant defects, prove each one turns the gate red
import fs from "node:fs";

const read = (f) => fs.readFileSync(new URL(`../${f}`, import.meta.url), "utf8");
const HAN = /[一-鿿]/;

export function checkData(j) {
  const errs = [];
  const e = (m) => errs.push(m);
  // 1. Every visible string is an (en, zh) pair whose zh half contains Chinese.
  const walk = (v, p) => {
    if (Array.isArray(v)) return v.forEach((x, i) => walk(x, `${p}[${i}]`));
    if (v && typeof v === "object") {
      if (typeof v.en === "string" && "zh" in v && !HAN.test(v.zh ?? "")) e(`${p}: zh twin missing or not Chinese`);
      for (const [k, x] of Object.entries(v)) walk(x, `${p}.${k}`);
    }
  };
  walk(j, "jma");
  // 2. The name (Paul: JMA = Joyful Martial Arts 2026-12-09; 中文 歡樂武道 in Traditional characters 2026-12-11, sounding like 欢乐舞蹈; was 欢乐武学 on 2026-12-10).
  if (j.name?.en !== "Joyful Martial Arts") e("name.en must be Joyful Martial Arts");
  if (j.name?.zh !== "歡樂武道") e("name.zh must be 歡樂武道");
  const all = JSON.stringify(j);
  for (const old of ["JLM", "喜乐武术", "快乐武术", "快乐武学", "喜乐颂", "a free martial art"])
    if (all.includes(old)) e(`retired wording is back: ${old}`);
  // 3. The memorial names him in full, and only the memorial does.
  if (!/Jacky Jiecai Liang/.test(j.memorial?.en ?? "") || !/梁杰财/.test(j.memorial?.zh ?? "")) e("memorial must name Jacky Jiecai Liang (梁杰财)");
  for (const k of ["title", "name", "plain"]) if (/jacky|梁杰财/i.test(JSON.stringify(j[k] ?? ""))) e(`${k}: his name belongs in the memorial line only`);
  // 4. Three pillars × three moves; open licence; milestones in date order.
  if (j.pillars?.length !== 3 || j.pillars.some((p) => p.moves?.length !== 3)) e("pillars: 3 pillars × 3 moves");
  if (j.license?.id !== "CC BY-SA 4.0") e("license.id must be CC BY-SA 4.0");
  const by = (j.milestones?.list ?? []).map((m) => m.by);
  if (by.length !== 3 || by.some((d, i) => i && d <= by[i - 1])) e("milestones: 3, in date order");
  if (!/988/.test(JSON.stringify(j.safety ?? ""))) e("safety must carry 988");
  // 5. JMA101 status board (2026-12-17): every item has a known state; links are https; Paul's items are only decisions.
  const st = j.jma101?.states ?? {}, items = j.jma101?.items ?? [];
  if (!items.length) e("jma101.items: the JMA101 board is empty");
  for (const x of items) {
    if (!(x.state in st)) e(`jma101.${x.id}: state "${x.state}" is not one of ${Object.keys(st).join(", ")}`);
    if (x.link && !/^https:\/\//.test(x.link)) e(`jma101.${x.id}: link must be https`);
    // the board is public: a link into a private repository is a 404 for every reader but Paul (2026-12-17)
    if (/github\.com\/wjlgatech\/(ContentFactory|anyagent|agentic-glasses)\b/i.test(x.link ?? "")) e(`jma101.${x.id}: links a private repository; link a public record instead (docs/JMA101.md)`);
  }
  if (new Set(items.map((x) => x.id)).size !== items.length) e("jma101.items: ids repeat");
  return errs;
}

const START = "<!-- references:start (generated from data/references.json — run `make refs`) -->";
const END = "<!-- references:end -->";
export function refsBlock(r) {
  const rows = r.refs.map((x) => `| [${x.id}](${x.url}) | ${x.kind} | ${x.visibility} | ${x.role} |`);
  return [START, "| Repo / page | Kind | Visibility | What it is to JMA |", "|---|---|---|---|", ...rows, END].join("\n");
}
export function checkRefs(r, readme) {
  const errs = [];
  for (const x of r.refs) {
    if (!/^https:\/\//.test(x.url)) errs.push(`references: ${x.id} needs an https url`);
    if (!["public", "private"].includes(x.visibility)) errs.push(`references: ${x.id} visibility must be public|private`);
  }
  const i = readme.indexOf(START), k = readme.indexOf(END);
  if (i < 0 || k < 0) errs.push("README: references block markers missing");
  else if (readme.slice(i, k + END.length) !== refsBlock(r)) errs.push("README: references block drifted from data/references.json — run `make refs`");
  return errs;
}

function main() {
  const j = JSON.parse(read("data/jma.json"));
  const r = JSON.parse(read("data/references.json"));
  let readme = read("README.md");
  if (process.argv.includes("--write")) {
    const i = readme.indexOf(START), k = readme.indexOf(END);
    readme = readme.slice(0, i) + refsBlock(r) + readme.slice(k + END.length);
    fs.writeFileSync(new URL("../README.md", import.meta.url), readme);
    console.log("✓ README references block regenerated");
    return;
  }
  if (process.argv.includes("--selftest")) {
    const plants = [
      ["old Chinese name", (x) => { x.name.zh = "喜乐武术"; }],
      ["simplified 2026-12-10 name", (x) => { x.name.zh = "欢乐武学"; }],
      ["JLM is back", (x) => { x.glance.what.en += " JLM"; }],
      ["his name in the title", (x) => { x.title.en += " (Jacky Liang)"; }],
      ["missing zh twin", (x) => { x.glance.what.zh = "Joyful"; }],
      ["licence changed", (x) => { x.license.id = "All rights reserved"; }],
      ["milestones out of order", (x) => { x.milestones.list[0].by = "2099-01-01"; }],
      ["two moves in a pillar", (x) => { x.pillars[0].moves.pop(); }],
      ["a JMA101 item with an unknown state", (x) => { x.jma101.items[0].state = "done-ish"; }],
      ["a JMA101 link into a private repo", (x) => { x.jma101.items[0].link = "https://github.com/wjlgatech/ContentFactory/pull/27"; }],
    ];
    let ok = 0;
    for (const [name, f] of plants) { const x = structuredClone(j); f(x); if (checkData(x).length) ok++; else console.error(`✗ planted "${name}" was NOT caught`); }
    if (checkRefs(r, readme.replace("| public |", "| publik |")).length) ok++; else console.error("✗ planted README drift was NOT caught");
    const n = plants.length + 1;
    console.log(`${ok === n ? "✓" : "✗"} selftest: ${ok}/${n} planted defects caught`);
    process.exit(ok === n ? 0 : 1);
  }
  const errs = [...checkData(j), ...checkRefs(r, readme)];
  if (errs.length) { console.error("✗ JMA check:\n  " + errs.join("\n  ")); process.exit(1); }
  console.log(`✓ JMA check: name 歡樂武道 / Joyful Martial Arts, ${j.pillars.length}×3 moves, every string bilingual, ${r.refs.length} references in sync`);
}
main();
