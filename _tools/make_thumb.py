"""Make a site thumbnail from page 1 of a guide PDF.
Usage: python3 _tools/make_thumb.py guides/<id>.pdf thumbs/<id>.png
"""
import sys, subprocess, tempfile, os
from PIL import Image, ImageChops
pdf, out = sys.argv[1], sys.argv[2]
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["pdftoppm", "-r", "90", "-png", "-f", "1", "-l", "1", "-singlefile", pdf, os.path.join(d, "cov")], check=True)
    im = Image.open(os.path.join(d, "cov.png")).convert("RGB")
im = im.crop((0, 0, im.width, int(im.height * 0.93)))          # drop the page footer
box = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
im = im.crop(box)
im.resize((480, int(480 * im.height / im.width))).save(out, optimize=True)
print("thumb:", out, im.size)
