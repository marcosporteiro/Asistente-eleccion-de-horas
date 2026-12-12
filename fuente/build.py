"""Arma index.html autocontenido: python fuente/build.py"""
from pathlib import Path

d = Path(__file__).parent
html = (d / "app.html").read_text(encoding="utf-8")
lib = (d / "lib" / "pdf.min.js").read_text(encoding="utf-8")
wrk = (d / "lib" / "pdf.worker.min.js").read_text(encoding="utf-8")
for s in (lib, wrk):
    assert "</script" not in s.lower()
html = html.replace("/*__PDFJS__*/", lib, 1).replace("/*__PDFJS_WORKER__*/", wrk, 1)
out = d.parent / "index.html"
out.write_text(html, encoding="utf-8")
print(f"OK {out} ({out.stat().st_size/1e6:.2f} MB)")
