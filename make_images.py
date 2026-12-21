"""Cut the web figures out of poster.pdf. Needs poppler (pdftoppm, pdfinfo, pdftotext).
Run from the repo root: python3 make_images.py poster.pdf img"""
import re, subprocess, sys, pathlib
pdf, out = sys.argv[1], pathlib.Path(sys.argv[2]); DPI = 100
run = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True).stdout
w, h = (float(x) / 72 for x in re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", run("pdfinfo", pdf)).groups())
assert abs(w - 33.11) < .1 and abs(h - 46.81) < .1, f"page is {w:.2f} x {h:.2f} in, expected A0 portrait 33.11 x 46.81"
text = " ".join(run("pdftotext", pdf, "-").split())
for need in () if "--skip-text-check" in sys.argv else ("alphabetically", "next idea", "separate fit", "command delay"):
    assert need in text, f"'{need}' not in the PDF: this is not the v14 poster"
# name: left, top, right, bottom in inches on the A0 page
BOX = {"setup": (15.2, 6.55, 32.25, 15.5), "a1": (0.9, 19.35, 16.36, 27.55), "b1": (16.9, 19.35, 32.3, 27.55),
       "method": (0.8, 27.75, 32.35, 33.6), "a2": (0.9, 34.4, 16.36, 41.23), "b2": (16.9, 34.4, 32.3, 41.23),
       "ablation": (0.9, 41.78, 16.2, 45.72), "robustness": (16.9, 41.78, 32.3, 45.72)}
out.mkdir(exist_ok=True)
for name, (l, t, r, b) in BOX.items():
    run("pdftoppm", "-png", "-r", str(DPI), "-singlefile", "-x", str(int(l * DPI)), "-y", str(int(t * DPI)),
        "-W", str(int((r - l) * DPI)), "-H", str(int((b - t) * DPI)), pdf, str(out / name))
    print(name, "ok")
