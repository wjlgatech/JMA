# JMA brand: one logo, every outlet

**What it is:** the JMA01 logo: a big orange horse running, a small purple horse running inside it, and the text
"JMA 追馬". `jma01-logo.png` is the **master**; every other
file here is made from it by `scripts/make_brand.py`, so a new logo is one file swap plus one command.

**Why one master:** each outlet crops differently. Avatars are cut to a circle, and banners show only a centred
"safe area" on phones. A file made for one outlet looks broken on another, so each outlet gets its own size.

| File | Goes to | Size / rule | Carried yet? |
|---|---|---|---|
| `jma01-logo-transparent.png` | README, futuremake.io/jma header, slides | trimmed, transparent | README ✅ · futuremake.io/jma header, tab icon and link preview ✅ (agentic-portfolio #822) |
| `jma01-avatar-800.png` | YouTube channel picture, WhatsApp group icon, X / Facebook / Instagram / 小红书 / Bilibili avatar | 800 × 800, content inside the circle | YouTube ✅ (2026-12-27) · WhatsApp group: Paul (group icon is set from the phone) · others: when each account exists |
| `jma01-avatar-512.png` · `-192` · `-180` · `-32` | app icons, apple-touch icon, favicon | square | when JMA gets its own domain |
| `banner-youtube-2560x1440.png` | YouTube channel banner | 2560 × 1440, all text inside 1546 × 423 | ✅ 2026-12-27 (plus `jma01-avatar-180.png` as the video watermark) |
| `header-x-1500x500.png` | X profile header | 1500 × 500 | when the X account exists |
| `cover-facebook-group-1640x856.png` | Facebook group cover | 1640 × 856 | when the group exists |
| `social-preview-github-1280x640.png` | GitHub repo → Settings → Social preview | 1280 × 640 | ✅ 2026-12-27 |
| `og-1200x630.png` | link previews (Open Graph) | 1200 × 630 | futuremake.io/jma ✅ |

WeChat groups cannot take a custom picture (WeChat builds the group icon from members' photos); the WeChat
official account (订阅号) takes `jma01-avatar-800.png` when it is registered.

Rebuild: `uv run --with pillow python scripts/make_brand.py` (macOS fonts: Avenir Next, Hiragino Sans GB).
