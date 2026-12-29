"""Gera um único HTML com fontes e fotos embutidas. Uso: python3 ferramentas/empacotar.py saida.html"""
import base64, json, pathlib, sys
raiz = pathlib.Path(__file__).parent.parent / "docs"
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
h = (raiz / "index.html").read_text()
for f in (raiz / "fontes").glob("*.woff2"):
    h = h.replace(f"fontes/{f.name}", f"data:font/woff2;base64,{b64(f)}")
fotos = {f.stem: f"data:image/jpeg;base64,{b64(f)}" for f in (raiz / "fotos").glob("*.jpg")}
h = h.replace("<script>", f"<script>window.FOTOS={json.dumps(fotos)};</script>\n<script>", 1)
pathlib.Path(sys.argv[1]).write_text(h)
