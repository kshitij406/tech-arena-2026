"""Render the video slides: HTML pages -> 1920x1080 PNGs (headless Chrome) -> slides.pdf.

    python3 docs/video/source/build.py            # build all 20
    python3 docs/video/source/build.py 4 11       # rebuild some slides (PDF is rebuilt from all PNGs)

Needs google-chrome (or chromium) and Pillow. Each page also runs a layout check in the
browser (overflow, clipped text, anything inside the bottom-left webcam area); problems
are printed and the script exits non-zero.
"""

import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from slides import FOOTER, SLIDES  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "slides"
PDF = HERE.parent / "slides.pdf"
W, H = 1920, 1080
CAM = (0, H - 280, 460, H)  # bottom-left webcam area (420x240 plus margin), kept empty

CSS = """
:root { --bg:#F6F5F1; --ink:#1F2328; --muted:#5B6470; --accent:#0F766E; --accent-soft:#D9EFEC;
        --line:#D5D2CA; --bad:#B4532A; --bad-soft:#F6E3D8; --good:#1E7A46; --good-soft:#DDF0E3; --card:#FFFFFF; }
* { box-sizing:border-box; margin:0; padding:0; }
html, body { width:1920px; height:1080px; overflow:hidden; background:var(--bg); }
body { font-family:"Noto Sans","DejaVu Sans",sans-serif; color:var(--ink); font-size:36px; line-height:1.3; }
.slide { position:relative; width:1920px; height:1080px; padding:84px 120px 0 120px; }
.slide::before { content:""; position:absolute; left:0; top:0; width:18px; height:1080px; background:var(--accent); }
h1 { font-size:62px; line-height:1.15; font-weight:700; margin-bottom:46px; letter-spacing:-0.5px; }
.content { position:relative; }
.footer { position:absolute; right:120px; bottom:52px; font-size:28px; color:var(--muted); }
.footer b { color:var(--accent); font-weight:700; margin-left:22px; }
.label { font-size:28px; color:var(--muted); margin-top:28px; }
.why { font-size:36px; margin-top:44px; max-width:1560px; }
.why.big { font-size:52px; font-weight:700; color:var(--accent); }
small { font-size:28px; color:var(--muted); }
code { font-family:"Noto Sans Mono","DejaVu Sans Mono",monospace; font-size:30px; }

/* title and heading slides */
.title .slide, .heading .slide { padding-top:300px; }
.t-main { font-size:96px; font-weight:800; letter-spacing:-1px; line-height:1.05; }
.t-line { font-size:40px; color:var(--muted); margin-top:28px; }
.t-line:first-of-type { margin-top:56px; color:var(--ink); }
.q { font-size:40px; font-weight:700; color:var(--accent); text-transform:uppercase; letter-spacing:4px; }
.h-main { font-size:92px; font-weight:800; margin-top:24px; letter-spacing:-1px; line-height:1.08; }

/* cards */
.cards { display:flex; gap:48px; }
.cards.two .card { flex:1; }
.card { background:var(--card); border:2px solid var(--line); border-radius:22px; padding:36px 40px; }
.card.big { display:flex; align-items:center; gap:36px; font-size:48px; font-weight:700; padding:56px 48px; }
.card .num { width:96px; height:96px; border-radius:50%; background:var(--accent); color:#fff; display:flex;
             align-items:center; justify-content:center; font-size:52px; flex:none; }
.card .tag { font-size:28px; font-weight:700; text-transform:uppercase; letter-spacing:2px; color:var(--accent); margin-bottom:16px; }
.card p { margin-top:16px; }
.card ul { list-style:none; }
.card li { padding:10px 0 10px 40px; position:relative; }
.card li::before { content:"•"; position:absolute; left:6px; color:var(--accent); }
.card.good { border-color:var(--good); background:var(--good-soft); }
.card.good .tag { color:var(--good); }
.card.bad { border-color:var(--bad); background:var(--bad-soft); }
.card.bad .tag { color:var(--bad); }
.cols .card ul { font-size:40px; }

/* architecture */
.arch { display:flex; flex-direction:column; align-items:center; width:1400px; margin-left:230px; }
.box { background:var(--card); border:3px solid var(--accent); border-radius:18px; padding:16px 36px; text-align:center;
       display:flex; flex-direction:column; min-width:520px; }
.box b { font-family:"Noto Sans Mono",monospace; font-size:36px; }
.box span { font-size:30px; color:var(--muted); }
.box.assess { background:var(--accent-soft); }
.arrow { font-size:44px; color:var(--accent); line-height:1.1; }
.split { display:grid; grid-template-columns:1fr 1fr; width:1100px; text-align:center; }
.pair { display:flex; gap:60px; }
.filters { display:flex; align-items:center; gap:16px; margin-top:44px; margin-left:230px; flex-wrap:wrap; }
.flabel { font-weight:700; margin-right:8px; }
.chip { background:var(--card); border:2px solid var(--line); border-radius:999px; padding:10px 30px; font-size:34px; }
.chip.pref { background:var(--accent); color:#fff; border-color:var(--accent); }
.chip.warn { border-color:var(--bad); color:var(--bad); background:var(--bad-soft); }
.sep { color:var(--muted); font-size:36px; }

/* code panels */
.code { background:#1E2329; color:#E8E6E1; border-radius:20px; padding:26px 40px 30px 40px; width:1680px; }
.codehead { font-family:"Noto Sans",sans-serif; font-size:28px; color:#9FB7B3; margin-bottom:6px; }
.code pre { font-family:"Noto Sans Mono","DejaVu Sans Mono",monospace; font-size:29px; line-height:1.36; white-space:pre; }
.code .out { margin-top:18px; }
.code pre.out { color:#9FE3C8; }
.code.small pre { font-size:30px; }
.clear { margin-left:360px; width:1320px !important; max-width:1320px; }  /* keeps tall blocks out of the webcam corner */

/* before and after grid */
.ba { display:grid; grid-template-columns:230px 1fr 60px 1fr 60px 1fr; gap:22px 14px; align-items:stretch; }
.bh { font-size:28px; font-weight:700; text-transform:uppercase; letter-spacing:2px; color:var(--accent); }
.who { font-weight:700; font-size:34px; display:flex; align-items:center; }
.cell { background:var(--card); border:2px solid var(--line); border-radius:18px; padding:22px 26px; font-size:32px; }
.cell.bad { background:var(--bad-soft); border-color:var(--bad); }
.cell.good { background:var(--good-soft); border-color:var(--good); font-weight:700; }
.cell.good small { font-weight:400; }
.go { display:flex; align-items:center; justify-content:center; color:var(--accent); font-size:44px; }

/* flows and lanes */
.flow { display:flex; align-items:center; gap:22px; flex-wrap:wrap; }
.pill { background:var(--card); border:2px solid var(--line); border-radius:999px; padding:18px 36px; font-size:38px; }
.pill.warn { background:var(--bad-soft); border-color:var(--bad); color:var(--bad); font-weight:700; }
.fix { margin-top:64px; background:var(--good-soft); border:2px solid var(--good); border-radius:22px; padding:30px 44px; width:1300px; }
.fixlabel { font-size:28px; font-weight:700; text-transform:uppercase; letter-spacing:2px; color:var(--good); }
.fix ul { list-style:none; margin-top:10px; font-size:40px; }
.fix li { padding:8px 0; }
.fix li::before { content:"✓ "; color:var(--good); font-weight:700; }
.lanes { display:flex; flex-direction:column; gap:44px; margin-top:20px; }
.lane { display:flex; align-items:center; gap:18px; border-radius:22px; padding:30px 36px; border:2px solid; }
.lane.good { background:var(--good-soft); border-color:var(--good); }
.lane.bad { background:var(--bad-soft); border-color:var(--bad); }
.lane .dot { font-size:40px; }
.lane.good .dot { color:var(--good); } .lane.bad .dot { color:var(--bad); }
.lane .step { font-size:36px; }
.lane .strong { font-weight:800; }

/* four steps */
.steps4 { display:grid; grid-template-columns:repeat(4, 1fr); gap:30px; }
.steps4 .card { font-size:34px; min-height:260px; }

/* bars */
.bars { display:flex; flex-direction:column; gap:20px; width:1680px; }
.row { display:grid; grid-template-columns:600px 1fr 110px; align-items:center; gap:24px; }
.row .name { font-size:32px; }
.row .bar { display:block; height:44px; background:var(--accent); border-radius:10px; }
.row .pct { font-size:34px; font-weight:700; text-align:right; }
.bars .row:nth-child(n+3) .bar { background:#5FA8A0; }

/* chips grid */
.chips { display:flex; flex-wrap:wrap; gap:26px; width:1560px; }
.chips .chip { font-size:42px; padding:16px 40px; }

/* note anatomy */
.note { display:flex; gap:18px; flex-wrap:wrap; width:1680px; }
.seg { display:flex; flex-direction:column; align-items:center; gap:10px; }
.seg code { background:#1E2329; color:#E8E6E1; border-radius:14px; padding:16px 22px; font-size:40px; }
.seg span { font-size:28px; color:var(--muted); }

/* Round 2 additions */
.h-sub { font-size:44px; color:var(--muted); margin-top:30px; max-width:1500px; }
.hero { padding-top:110px; }
.t-line.first { margin-top:48px; color:var(--ink); }
.tiles { display:flex; gap:28px; margin-top:70px; margin-left:340px; }
.tile { background:var(--card); border:2px solid var(--line); border-radius:20px; padding:22px 30px; display:flex; flex-direction:column; min-width:200px; }
.tile b { font-size:54px; color:var(--accent); line-height:1.1; }
.tile span { font-size:28px; color:var(--muted); }
.tile.wide { flex:1; }
.tile.wide b { font-size:40px; }
.tiles.small { margin-top:56px; }
.row2 { display:flex; gap:44px; align-items:flex-start; }
.row2.tight { margin-top:30px; }
.row2.tight .card { flex:1; font-size:32px; padding:26px 32px; }
.stack { display:flex; flex-direction:column; gap:26px; flex:1; }
.stack .card { font-size:32px; padding:26px 32px; }
.stack .card b { font-size:36px; }
.stack .card p { font-size:30px; }
.stack.narrow { max-width:560px; }
.win { background:#1E2329; border-radius:18px; overflow:hidden; box-shadow:0 10px 30px rgba(0,0,0,.18); flex:none; }
.win.editor { background:#FBFAF7; border:2px solid var(--line); }
.wbar { display:flex; align-items:center; gap:10px; padding:14px 20px; background:#2B3138; }
.win.editor .wbar { background:#ECEAE4; }
.wd { width:16px; height:16px; border-radius:50%; display:inline-block; }
.wd.r { background:#E0645C; } .wd.y { background:#E5B94D; } .wd.g { background:#5DBB63; }
.wtitle { font-size:28px; color:#C9D1D9; margin-left:14px; font-family:"Noto Sans Mono",monospace; }
.win.editor .wtitle { color:var(--muted); }
.win pre { font-family:"Noto Sans Mono","DejaVu Sans Mono",monospace; font-size:28px; line-height:1.38; padding:20px 28px 24px 28px; color:#E8E6E1; white-space:pre; }
.win.editor pre { color:var(--ink); }
.win.wide pre { font-size:28px; }
.dim { color:#8B949E; } .hunk { color:#79C0FF; } .del { color:#FF9A92; } .add { color:#8BE09B; }
.hl { border-radius:8px; padding:0 6px; font-weight:700; }
.hl.yes { background:#2E7D5B; color:#fff; } .hl.no { background:#4A5560; color:#fff; }
.clear2 { margin-left:340px; margin-top:26px; }
.steps4.short + .clear2 pre { font-size:28px; line-height:1.3; padding-top:14px; padding-bottom:16px; }
.label.r { margin-left:340px; }
.steps4.short .card { min-height:0; font-size:30px; padding:24px 28px; }
.dims { display:flex; flex-wrap:wrap; align-items:center; gap:14px; margin-top:40px; margin-left:340px; max-width:1340px; }
.dims .chip { font-size:30px; padding:8px 24px; }
.chip.new { border-color:var(--good); background:var(--good-soft); color:var(--good); font-weight:700; }
.cards.three { margin-top:46px; }
.cards.three .card { flex:1; font-size:32px; padding:28px 32px; }
.flow.calc .pill { font-size:32px; padding:14px 26px; }
.flow.calc .sep { font-size:32px; }
.pill.ok { background:var(--good-soft); border-color:var(--good); color:var(--good); font-weight:700; }
.banner { margin-top:44px; margin-left:340px; background:var(--accent); color:#fff; border-radius:20px; padding:28px 40px; font-size:40px; font-weight:700; }
.hbar { display:grid; grid-template-columns:230px 1fr 70px; align-items:center; gap:16px; margin-top:20px; }
.hn { font-size:30px; } .hv { font-size:34px; font-weight:700; text-align:right; }
.hb { display:block; height:40px; background:var(--accent); border-radius:10px; }
.hb.bad { background:var(--bad); }
.chart { flex:none; }
.chart .gl { stroke:var(--line); stroke-width:2; }
.chart .ax { font-size:28px; fill:var(--muted); font-family:"Noto Sans",sans-serif; }
.chart .area { fill:var(--accent-soft); }
.chart .ln1 { fill:none; stroke:var(--accent); stroke-width:5; stroke-linejoin:round; }
.chart .bar.c1 { fill:#D5D2CA; } .chart .bar.c2 { fill:var(--accent-soft); }
.chart .dot.c1 { fill:var(--muted); } .chart .dot.c2 { fill:var(--accent); }
.chart .dot.pend { fill:none; stroke:var(--accent); stroke-width:4; stroke-dasharray:6 5; }
.chart .band { fill:var(--good-soft); stroke:var(--good); stroke-width:2; rx:16; }
.chart .bandt { font-size:30px; fill:var(--good); font-weight:700; font-family:"Noto Sans",sans-serif; }
.chart .axis { stroke:var(--ink); stroke-width:4; }
.chart .node { fill:var(--ink); } .chart .node.rev { fill:var(--accent); }
.chart .ev { fill:var(--bad); }
.chart .lab { font-size:30px; fill:var(--ink); font-family:"Noto Sans",sans-serif; }
"""

CHECK_JS = """
<script>
window.addEventListener('load', () => {
  const W = %d, H = %d, cam = [%d, %d, %d, %d];
  const problems = [];
  const all = document.querySelectorAll('.slide *');
  for (const el of all) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const name = el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : '');
    if (r.right > W - 40 || r.bottom > H - 30 || r.left < 0 || r.top < 0) problems.push('outside the page: ' + name);
    const cs = getComputedStyle(el);
    const draws = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())
      || cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || parseFloat(cs.borderTopWidth) > 0 || ['PRE','CODE','IMG','svg'].includes(el.tagName);
    if (draws && !el.closest('.footer') && r.left < cam[2] && r.bottom > cam[1] && r.right > cam[0] && r.top < cam[3])
      problems.push('in the webcam area: ' + name);
    if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).overflow !== 'visible') problems.push('clipped: ' + name);
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (el.childNodes.length && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && fs < 28)
      problems.push('font below 28px: ' + name + ' ' + fs);
  }
  document.body.setAttribute('data-check', problems.length ? [...new Set(problems)].join(' | ') : 'ok');
});
</script>
"""


def page(i: int, s: dict) -> str:
    kind = s["kind"]
    if kind == "title":
        lines = "".join(f'<div class="t-line">{html.escape(t)}</div>' for t in s["lines"])
        inner = f'<div class="t-main">{html.escape(s["title"])}</div>{lines}'
    elif kind == "heading":
        sub = f'<div class="h-sub">{html.escape(s["sub"])}</div>' if s.get("sub") else ""
        inner = f'<div class="q">{html.escape(s["q"])}</div><div class="h-main">{html.escape(s["title"])}</div>{sub}'
    else:
        h1 = f'<h1>{html.escape(s["title"])}</h1>' if s["title"] else ""
        inner = f'{h1}<div class="content">{s["html"]}</div>'
    footer = f'<div class="footer">{html.escape(FOOTER)}<b>{i}/{len(SLIDES)}</b></div>'
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body class="{kind}"><div class="slide">{inner}{footer}</div>'
            + CHECK_JS % (W, H, *CAM) + "</body></html>")


def chrome() -> str:
    for c in ("google-chrome", "chromium", "chromium-browser"):
        if shutil.which(c):
            return c
    sys.exit("google-chrome or chromium is needed")


def main() -> None:
    want = {int(a) for a in sys.argv[1:]} or set(range(1, len(SLIDES) + 1))
    OUT.mkdir(parents=True, exist_ok=True)
    exe = chrome()
    failed = False
    with tempfile.TemporaryDirectory() as tmp:
        for i, s in enumerate(SLIDES, 1):
            if i not in want:
                continue
            src = Path(tmp) / f"{i:02}.html"
            src.write_text(page(i, s), encoding="utf-8")
            flags = [exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                     f"--window-size={W},{H}", "--virtual-time-budget=2000"]
            dom = subprocess.run(flags + ["--dump-dom", src.as_uri()], capture_output=True, text=True).stdout
            m = re.search(r'data-check="([^"]*)"', dom)
            check = html.unescape(m.group(1)) if m else "no check result"
            png = OUT / f"{i:02}.png"
            subprocess.run(flags + [f"--screenshot={png}", src.as_uri()], capture_output=True)
            size = Image.open(png).size if png.exists() else None
            ok = check == "ok" and size == (W, H)
            failed |= not ok
            print(f"{i:02}: {'ok' if ok else 'PROBLEM'}  {'' if check == 'ok' else check}  {'' if size == (W, H) else size}")
    pngs = [OUT / f"{i:02}.png" for i in range(1, len(SLIDES) + 1)]
    if all(p.exists() for p in pngs):
        imgs = [Image.open(p).convert("RGB") for p in pngs]
        imgs[0].save(PDF, save_all=True, append_images=imgs[1:], resolution=96)
        print(f"wrote {PDF.relative_to(HERE.parent.parent.parent)} ({len(imgs)} pages)")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
