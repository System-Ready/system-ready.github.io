#!/usr/bin/env python3
"""Genera index.html y libros/*.html a partir de los titulos-publicados.tex de los libros.
Para añadir enlaces de Amazon por libro e idioma, rellena AMAZON y vuelve a ejecutar."""
import re, html, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(__file__).resolve().parent
AUTOR = "https://www.amazon.es/stores/Gin%C3%A9s-Carrascal-de-las-Heras/author/B0HFDD9SYX?ref=ap_rdr&shoppingPortalEnabled=true"
# URL de la ficha / previsualización en Amazon, por libro e idioma ("" = sin enlace todavía)
AMAZON = {
  "metropolis": {"es": "", "en": ""},
  "creador":    {"es": "", "en": ""},
  "maquinas":   {"es": ""},
  "lagrimas":   {"es": ""},
}
REPOS = {"metropolis": {"es": "De_Metroopolis_a_ChatGPT", "en": "From_Metropolis_to_ChatGPT"},
         "creador": {"es": "El_Creador_y_la_Criatura", "en": "The_Creator_and_the_Creature"},
         "maquinas": {"es": "Maquinas_que_aprenden_de_nosotros"},
         "lagrimas": {"es": "Lagrimas_en_la_lluvia"}}

ACC = {"'":"\u0301","~":"\u0303","\"":"\u0308"}
def tex2html(t):
    t = re.sub(r"\\([’'~\"])\{?\\?([a-zA-Z])\}?", lambda m: __import__("unicodedata").normalize("NFC", m[2].replace("i","i")+ACC[m[1]]), t)
    t = t.replace("---","—").replace("``","“").replace("''","”").replace("\\_","_")
    t = html.escape(t, quote=False)
    t = re.sub(r"\\emph\{([^}]*)\}", r"<i>\1</i>", t)
    return t.strip()

def fichas(path, en):
    s = path.read_text()
    lines = s.splitlines()
    if en:  # en inglés: solo líneas no comentadas
        lines = [l for l in lines if not l.lstrip().startswith("%")]
    else:
        lines = [l for l in lines if not l.lstrip().startswith("%")]
    s = "\n".join(lines)
    out = []
    for blk in s.split("\\subsection*{")[1:]:
        title, rest = blk.split("}", 1)
        sub = re.search(r"\\emph\{(.*?)\}\s*\n", rest)[1]
        rest = rest.split("\\ilustracionlateral",1)[1].split("\n",1)[1]
        rest = rest.split("\\clearpage")[0]
        paras = [tex2html(p) for p in re.split(r"\n\s*\n", rest) if p.strip()]
        out.append((tex2html(title), tex2html(sub), paras))
    return out

es = fichas(B/"Lagrimas_en_la_lluvia/frontmatter/titulos-publicados.tex", False)
en = fichas(B/"The_Creator_and_the_Creature/frontmatter/titulos-publicados.tex", True)
LIB = []
for i, slug in enumerate(["metropolis", "creador", "maquinas"]):
    d = {"slug": slug, "n": i+1, "es": es[i]}
    if "en" in REPOS[slug]: d["en"] = en[i]
    LIB.append(d)
LIB.append({"slug": "lagrimas", "n": 4, "es": ("Lágrimas en la lluvia",
  "La conciencia ante la muerte y la promesa de continuar vista a través de la ciencia ficción", [
  "¿Qué queda del yo cuando el cuerpo deja de ser único, irreemplazable o incluso necesario? Este ensayo personal usa el cine y las series de ciencia ficción como laboratorio de preguntas filosóficas y teológicas sobre la identidad, la muerte y la continuidad de la conciencia: fabricar una mente, implantar recuerdos, copiar o transferir el yo, sobrevivir a la muerte del cuerpo o disolverse en una conciencia colectiva.",
  "El hilo crítico que recorre todo el libro es la tensión entre el <b>dualismo</b> (la mente o el alma como algo separable del cuerpo) y el <b>hilemorfismo</b> (el alma como forma del cuerpo). Sobre ese fondo se leen las promesas del <b>transhumanismo</b> (mejorar y prolongar lo humano) y del <b>posthumanismo</b> (superarlo o disolverlo). Solo entran en el análisis mecanismos tecnológicos o pseudocientíficos: la magia queda fuera.",
  "Es el cuarto libro de la serie SISTEMA_INICIADO y continúa la conversación iniciada en <i>De Metrópolis a ChatGPT</i> y <i>El Creador y la Criatura</i>. Puede leerse de forma independiente."])})

CSS = (OUT/"estilo.css")
FLAG = {"es": "🇪🇸 Español", "en": "🇬🇧 English"}
def head(t, pre=""):
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title><meta name="author" content="Ginés Carrascal de las Heras"><link rel="icon" href="{pre}logo.jpeg">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}estilo.css"></head><body><main>'''
def foot():
    return f'<footer>© 2026 Ginés Carrascal de las Heras · <a href="https://github.com/System-Ready">github.com/System-Ready</a> · <a href="{html.escape(AUTOR)}" target="_blank" rel="noopener">Página de autor en Amazon</a></footer></main></body></html>\n'

# --- páginas de detalle
(OUT/"libros").mkdir(exist_ok=True)
for d in LIB:
    t, sub, ps = d["es"]
    langs = [l for l in ("es","en") if l in d]
    botones = "".join(f'<a class="btn" href="{html.escape(AMAZON[d["slug"]][l])}" target="_blank" rel="noopener">▶ Ver en Amazon · {FLAG[l]}</a>' for l in langs if AMAZON[d["slug"]].get(l))
    if not botones:
        botones = f'<a class="btn" href="{html.escape(AUTOR)}" target="_blank" rel="noopener">📚 Ver en la página de autor en Amazon</a>'
    h = head(f"{html.unescape(t)} · System-Ready", "../")
    h += f'<p class="volver"><a href="../">← SISTEMA_INICIADO</a></p>'
    h += f'<div class="detalle"><img class="portada" src="../img/{d["slug"]}.jpg" alt="Portada de {t}"><div>'
    h += f'<div class="n">LIBRO {d["n"]:02d}</div><h1 class="titulo">{t}</h1><p class="sub">{sub}</p>'
    h += '<div class="tags">' + "".join(f'<span class="tag">{FLAG[l]}</span>' for l in langs) + '</div>'
    h += f'<div class="botones">{botones}</div></div></div>'
    h += '<div class="texto">' + "".join(f"<p>{p}</p>" for p in ps) + '</div>'
    if "en" in d:
        te, se, pe = d["en"]
        h += f'<details class="texto" lang="en"><summary>🇬🇧 English edition: <i>{te}</i></summary><p class="sub">{se}</p>' + "".join(f"<p>{p}</p>" for p in pe) + '</details>'
    (OUT/f"libros/{d['slug']}.html").write_text(h + foot())

# --- portada: sustituye el bloque de libros
idx = (OUT/"index.html").read_text()
cards = '<div class="grid">\n' + "".join(
  f'''  <a class="card libro" href="libros/{d["slug"]}.html"><img src="img/{d["slug"]}.jpg" alt="Portada de {d["es"][0]}"><div><div class="n">LIBRO {d["n"]:02d}</div><h3>{d["es"][0]}</h3><p>{d["es"][1]}</p><div class="tags">{"".join(f'<span class="tag">{FLAG[l]}</span>' for l in ("es","en") if l in d)}</div></div></a>\n''' for d in LIB) + '</div>\n'
idx = re.sub(r"(<!--LIBROS-->).*?(<!--/LIBROS-->)", lambda m: m[1]+"\n"+cards+m[2], idx, flags=re.S)
(OUT/"index.html").write_text(idx)
print("ok", [d["slug"] for d in LIB])
