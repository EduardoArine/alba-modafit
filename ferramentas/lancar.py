"""Libera o site para o público. Rodar uma vez, com o domínio já ativo: python3 ferramentas/lancar.py
Tira o aviso de protótipo e o bloqueio de buscas e troca o endereço da prévia pelo domínio da loja."""
import pathlib
docs = pathlib.Path(__file__).parent.parent / "docs"
antigo, novo = "https://eduardoarine.github.io/alba-modafit/", "https://albamodafit.com.br/"
aviso = "Protótipo para aprovação. As medidas do provador são provisórias. Os dados da empresa entram antes do lançamento."
h = (docs / "index.html").read_text()
for texto, vezes in (('<meta name="robots" content="noindex">\n', 1), (aviso, 2)):
    assert h.count(texto) == vezes, f"Esperava {vezes}x: {texto[:40]}"
    h = h.replace(texto, "")
assert antigo in h
(docs / "index.html").write_text(h.replace(antigo, novo))
(docs / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {novo}sitemap.xml\n")
(docs / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{novo}</loc></url></urlset>\n')
print("Pronto. Falta apagar o Aviso do rodapé na aba Configurações da planilha.")
