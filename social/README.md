# social/: one JMA post, every outlet

**What it is.** One recipe card, many restaurant branches. Each piece lives once as `posts/<id>/post.json` (long form for
WeChat articles, a short form for feeds, both languages). ContentFactory's `syndicate` engine plates it for every outlet:
WeChat 公众号 (the source; it leads), 视频号, 小红书 RedNote, Bilibili, Weibo, Douyin, TikTok, YouTube, Facebook, Instagram,
LinkedIn, X. `ledger.json` records which outlet carries which version; `policy.json` holds what we expect each outlet to
reach, and it learns from the real numbers.

| File | What it holds |
|---|---|
| `intro.md` | the intro every outlet uses (Paul's words, verbatim, 中文 + English); the repo README carries it under a gate |
| `posts/<id>/post.json` | the single source: `version` (bump on every change), `title`/`title_short`, `summary`, `body` (long), `short` (feeds), `media`, `links`, `tags` |
| `ledger.json` | per post and outlet: version, state, url, the named approval, the prediction, the measures |
| `policy.json` | per outlet: expected 72-hour reach (log scale) and its 80 % band; scored history; reader feedback tags |
| `out/` (gitignored) | rendered payloads per outlet: `caption.txt`, `payload.json`, WeChat `article.html` |

**How (from a ContentFactory checkout):**

```
node engine/cli.mjs syndicate render  --dir <JMA>/social --post jma-60s-test     # payloads + what had to change, per outlet
node engine/cli.mjs syndicate approve --dir <JMA>/social --post jma-60s-test --by Paul   # only after Paul has read it
node engine/cli.mjs syndicate predict --dir <JMA>/social --post jma-60s-test     # feedforward, before posting
node engine/cli.mjs syndicate publish --dir <JMA>/social --post jma-60s-test --to wechat  # needs a verified 服务号
node engine/cli.mjs syndicate record  --dir <JMA>/social --post jma-60s-test --to xiaohongshu --state published --url <link>
node engine/cli.mjs syndicate measure --dir <JMA>/social --post jma-60s-test --to xiaohongshu --value 412   # at 72 h
node engine/cli.mjs syndicate learn   --dir <JMA>/social                         # feedback: update the policy, the one next change
```

Spec, WeChat research and the OEC card: ContentFactory `doc/spec/SYNDICATE-SPEC.md`. The agent skill: `/syndicate`.
