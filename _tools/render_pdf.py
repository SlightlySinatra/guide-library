"""Render a guide HTML file to a Letter PDF with the pink page footer.
Usage: python3 _tools/render_pdf.py /abs/path/guide.html /abs/path/out.pdf
"""
import sys
from playwright.sync_api import sync_playwright

src, out = sys.argv[1], sys.argv[2]
footer = """
<div style="width:100%;font-size:8px;font-family:sans-serif;color:#D6457A;text-align:center;padding-bottom:6px;">
  &#9829; {title} &middot; <span class="pageNumber"></span> &#9829;
</div>"""
with sync_playwright() as p:
    import os, shutil
    chrome = next((c for c in ["/usr/bin/google-chrome", shutil.which("chromium") or "", shutil.which("chromium-browser") or ""] if c and os.path.exists(c)), None)
    b = p.chromium.launch(executable_path=chrome, args=["--allow-file-access-from-files"]) if chrome else p.chromium.launch(args=["--allow-file-access-from-files"])
    pg = b.new_page()
    pg.goto("file://" + src, wait_until="networkidle")
    pg.evaluate("document.fonts.ready")
    import html as _h
    footer = footer.replace("{title}", _h.escape(pg.title()))
    pg.pdf(path=out, format="Letter", print_background=True, prefer_css_page_size=True,
           display_header_footer=True, header_template="<div></div>", footer_template=footer)
    b.close()
