"""Make docs/CONSTITUTION.pdf from docs/CONSTITUTION.md: 中文 first, then English (for the WeChat group).
Run: uv run --with markdown python scripts/make_constitution_pdf.py
Renders with headless Chrome (system fonts: PingFang SC / Hiragino for 中文). The markdown stays the source."""
import markdown, pathlib, subprocess, re, base64
R = pathlib.Path(__file__).resolve().parent.parent
md = (R / "docs/CONSTITUTION.md").read_text()
split = md.index("\n# 歡樂武道章程")
en, zh = md[:split].rstrip().rstrip("-").rstrip(), md[split:].strip()
# order flips in the PDF, so the pointers flip with it (the authority line is unchanged: English is the ground truth)
zh = zh.replace("英文版为准，下面是北京口味的复述。", "以英文版为准；本文是北京口味的复述，英文原文附在后面。")
en = en.replace("the 中文 below is a Beijing-style retelling", "the 中文 before it is a Beijing-style retelling")
GH = "https://github.com/wjlgatech/JMA/blob/main/docs/"
link = lambda s: re.sub(r"\]\((?!https?:)([^)]+)\)", lambda m: f"]({GH}{m.group(1)})", s)
html_zh, html_en = (markdown.markdown(link(x), extensions=["extra"]) for x in (zh, en))
logo = base64.b64encode((R / "brand/jma01-logo-transparent.png").read_bytes()).decode()
src = "https://github.com/wjlgatech/JMA/blob/main/docs/CONSTITUTION.md"
page = f"""<!doctype html><html><head><meta charset="utf-8"><title>歡樂武道章程 · The Articles of JMA · v0</title><style>
@page {{ size: A4; margin: 16mm 16mm 18mm; }}
body {{ font-family: "PingFang SC","Hiragino Sans GB","Avenir Next","Helvetica Neue",sans-serif; color:#141413; font-size:10.5pt; line-height:1.6; }}
.cover {{ text-align:center; margin: 6mm 0 8mm; }} .cover img {{ width: 34mm; }}
.cover .k {{ color:#d97757; letter-spacing:.08em; font-size:9pt; }}
h1 {{ font-size:19pt; line-height:1.3; margin:.2em 0 .4em; }} h2 {{ font-size:13pt; margin:1.1em 0 .3em; border-bottom:1px solid #e3e0d6; padding-bottom:2px; break-after: avoid; }}
blockquote {{ margin:.6em 0; padding:.4em .8em; background:#f0eee6; border-left:3px solid #d97757; }} blockquote p {{ margin:.2em 0; }}
li {{ margin:.15em 0; }} a {{ color:#6a5acd; text-decoration:none; }} hr {{ display:none; }}
.en {{ break-before: page; }} .src {{ margin-top:10mm; font-size:8.5pt; color:#6b6a63; text-align:center; }}
</style></head><body>
<div class="cover"><img src="data:image/png;base64,{logo}" alt="JMA"><div class="k">追馬 JMA · 歡樂武道 · JOYFUL MARTIAL ARTS</div></div>
<section class="zh">{html_zh}</section>
<section class="en">{html_en}</section>
<p class="src">中文在前，英文在后，以英文为准。Source / 原文: {src} · CC BY-SA 4.0</p>
</body></html>"""
tmp = R / "docs/.constitution.html"; tmp.write_text(page)
out = R / "docs/CONSTITUTION.pdf"
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={out}", f"--user-data-dir={R}/.chrome-pdf", tmp.as_uri()], check=True, capture_output=True)
tmp.unlink(); subprocess.run(["rm", "-rf", f"{R}/.chrome-pdf"])
print(out, out.stat().st_size, "bytes")
