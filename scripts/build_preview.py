#!/usr/bin/env python3
"""Build an optional local browser preview; requires markdown-it-py."""

from pathlib import Path
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
markdown = (ROOT / "README.md").read_text(encoding="utf-8")
body = MarkdownIt("commonmark", {"html": True}).enable("table").render(markdown)
body = body.replace('src="./assets/', 'src="../assets/').replace('srcset="./assets/', 'srcset="../assets/')

template = r'''<!doctype html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <link rel="icon" type="image/svg+xml" href="../assets/hero-light.svg">
  <title>Lucas Fang · GitHub profile preview</title>
  <style>
    :root { --page:#fbfbfd; --surface:#ffffff; --text:#1d1d1f; --muted:#6e6e73; --line:rgba(0,0,0,.09); --link:#0066cc; --subtle:#f5f5f7; }
    :root[data-theme="dark"] { --page:#0b0c0e; --surface:#151619; --text:#f5f5f7; --muted:#98989d; --line:rgba(255,255,255,.10); --link:#409cff; --subtle:#1c1e22; }
    * { box-sizing:border-box; }
    body { margin:0; background:var(--page); color:var(--text); font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",sans-serif; font-size:15px; line-height:1.65; }
    .toolbar { position:sticky; top:0; z-index:10; border-bottom:1px solid var(--line); background:var(--surface); }
    .toolbar-inner { max-width:1012px; margin:auto; padding:14px 24px; display:flex; align-items:center; justify-content:space-between; }
    .controls { display:flex; gap:6px; }
    button { background:transparent; border:1px solid var(--line); border-radius:999px; color:var(--muted); padding:6px 14px; font:inherit; font-size:13px; cursor:pointer; }
    button[aria-pressed="true"] { color:var(--link); border-color:var(--link); background:var(--subtle); }
    .frame { max-width:1012px; margin:28px auto 64px; border:1px solid var(--line); border-radius:18px; background:var(--surface); overflow:hidden; }
    .filebar { padding:14px 28px; font:12px ui-monospace,SFMono-Regular,Consolas,monospace; color:var(--muted); border-bottom:1px solid var(--line); display:flex; justify-content:space-between; }
    .markdown-body { padding:30px 42px; overflow-wrap:break-word; }
    .markdown-body a { color:var(--link); text-decoration:none; }
    .markdown-body a:hover { text-decoration:underline; }
    .markdown-body h1, .markdown-body h2, .markdown-body h3 { letter-spacing:-0.02em; color:var(--text); }
    .markdown-body h2 { margin-top:34px; padding-bottom:10px; border-bottom:1px solid var(--line); }
    .markdown-body img { max-width:100%; height:auto; }
    .markdown-body code { padding:2px 6px; background:var(--subtle); border-radius:6px; font:85% ui-monospace,SFMono-Regular,Consolas,monospace; }
    .markdown-body table { width:100%; border-collapse:collapse; margin:18px 0; font-size:14px; }
    .markdown-body th, .markdown-body td { border:1px solid var(--line); padding:10px 14px; text-align:left; }
    .markdown-body th { background:var(--subtle); }
    .markdown-body details > summary { color:var(--link); cursor:pointer; padding:10px 0; font-weight:600; }
    @media(max-width:700px) { .frame { margin:14px 10px 32px; } .markdown-body { padding:20px 18px; } }
  </style>
</head>
<body>
  <header class="toolbar">
    <div class="toolbar-inner">
      <strong>lucialuka / README.md</strong>
      <div class="controls">
        <button id="light" type="button" aria-pressed="true">Light</button>
        <button id="dark" type="button" aria-pressed="false">Dark</button>
      </div>
    </div>
  </header>
  <main class="frame">
    <div class="filebar"><span>GitHub Profile Preview</span><span>Adaptive light / dark SVGs</span></div>
    <article class="markdown-body">__README_BODY__</article>
  </main>
  <script>
    function setTheme(theme) {
      document.documentElement.dataset.theme = theme;
      document.documentElement.style.colorScheme = theme;
      for (const name of ['light', 'dark']) document.getElementById(name).setAttribute('aria-pressed', String(name === theme));
      for (const source of document.querySelectorAll('picture source')) {
        source.media = source.srcset.includes('-' + theme + '.svg') ? 'all' : 'not all';
      }
    }
    document.getElementById('light').addEventListener('click', () => setTheme('light'));
    document.getElementById('dark').addEventListener('click', () => setTheme('dark'));
    setTheme('light');
  </script>
</body>
</html>
'''

output = ROOT / "preview" / "index.html"
output.parent.mkdir(exist_ok=True)
output.write_text(template.replace("__README_BODY__", body), encoding="utf-8")
print(output)
