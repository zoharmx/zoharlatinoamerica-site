"""Para comprender #1 · El Sanedrín y la hechicería · narración y escenas. Lo usa montar.py.

Cada escena: id, capítulo (o None), voz y capas. En `voz`, cada «|» marca el
momento en que aparece la capa siguiente: N barras → N+1 capas.
Fuentes verificadas en arameo contra Sefaria (William Davidson) el 31-dic-2026:
Sanedrín 17a, 65b, 67b, 68a; Shabat 75a; Mishná Sanedrín 1:6 (71 jueces).
Texto de la página publicada: /para-comprender/sanedrin-hechiceria-5787/.
"""

PRONUNCIACION = [
    ("zoharlatinoamerica punto site", "Dsójar latinoamérica punto site"),
    ("Zohar", "Dsójar"), ("Zeira", "Zeirá"), ("Eliezer", "Eliezér"), ("Akiva", "Akivá"),
    ("Rava", "Ravá"), ("Yojanán", "Yojanán"), ("Shabat", "Shabát"),
]

def k(t): return f'<div class="kicker">{t}</div>'
def f(t): return f'<div class="fuente">{t}</div>'
def he(t, px=84, extra=""): return f'<div class="he" style="font-size:{px}px;{extra}">{t}</div>'
def p(t, px=54, extra=""): return f'<p style="font-size:{px}px;{extra}">{t}</p>'
def en(top, cuerpo): return f'<div style="position:absolute;top:{top}px;left:0;right:0;text-align:center">{cuerpo}</div>'
def cita(top, t, extra=""): return f'<div class="cita" style="top:{top}px;{extra}">{t}</div>'
ORO = "color:#d4aa4a"

def estrellas(n, sem, w=1920, h=1080, libre=(330, 1590, 180, 900)):
    """Estrellas doradas de cuatro puntas, fuera del rectángulo `libre` (x0, x1, y0, y1)."""
    import random
    r, s = random.Random(sem), ""
    while n:
        x, y = r.randrange(40, w-40), r.randrange(40, h-40)
        if libre[0] < x < libre[1] and libre[2] < y < libre[3]: continue
        q = r.uniform(5, 15); n -= 1
        s += (f'<path d="M{x} {y-q}L{x+q*.22} {y-q*.22}L{x+q} {y}L{x+q*.22} {y+q*.22}L{x} {y+q}L{x-q*.22} {y+q*.22}'
              f'L{x-q} {y}L{x-q*.22} {y-q*.22}Z" fill="#f2d68a" opacity="{r.uniform(.45, 1):.2f}"/>')
    return f'<svg style="position:absolute;inset:0" width="{w}" height="{h}">{s}</svg>'

def sello(x, y, esc=1.0):
    """Balanza del tribunal en SVG: el juez que pesa. Centro en (x, y)."""
    oro, osc = "#d9b04f", "#8a6a22"
    platillo = lambda cx: (f'<path d="M{cx-70} 40 Q{cx} 110 {cx+70} 40Z" fill="{oro}" opacity=".9"/>'
                           f'<path d="M{cx} -60 L{cx-66} 40 M{cx} -60 L{cx+66} 40" stroke="{oro}" stroke-width="2.5"/>')
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;overflow:visible" width="10" height="10"><g transform="scale({esc})">'
            '<defs><radialGradient id="au"><stop offset="0" stop-color="#e9a92a" stop-opacity=".28"/><stop offset="1" stop-color="#e9a92a" stop-opacity="0"/></radialGradient></defs>'
            '<circle cx="0" cy="0" r="290" fill="url(#au)"/>'
            f'<rect x="-7" y="-150" width="14" height="300" fill="{oro}"/><circle cx="0" cy="-162" r="16" fill="{oro}"/>'
            f'<path d="M-90 150 L90 150 L60 125 L-60 125Z" fill="{osc}"/>'
            f'<rect x="-170" y="-128" width="340" height="10" rx="5" fill="{oro}" transform="rotate(-4)"/>'
            f'<g transform="translate(0 -10) rotate(-4) translate(0 10)">{platillo(-165)}{platillo(165)}</g>'
            '</g></svg>')

def semicirculo(n=71, cx=960, cy=1040, r0=230, filas=4, resalta=()):
    """Los 71 jueces del Gran Sanedrín (Mishná Sanedrín 1:6), en media luna."""
    import math
    s, k_ = "", 0
    por = [14, 17, 19, 21]
    for fi in range(filas):
        r = r0 + fi*70
        for j in range(por[fi]):
            a = math.pi + math.pi*(j+.5)/por[fi]
            x, y = cx + r*math.cos(a), cy + r*math.sin(a)*.62
            c = "#f0cf73" if k_ in resalta else "#7d88b3"
            s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="{c}"/>'; k_ += 1
    return f'<svg style="position:absolute;inset:0" width="1920" height="1080">{s}</svg>'

# ───────────────────────── Video de YouTube (16:9) ─────────────────────────
PARTES = [
[
 dict(id="gancho", cap="Los jueces debían saber magia", voz=
  "Para sentarse en el tribunal más alto del pueblo judío no bastaba con ser sabio. | "
  "El Talmud pone una condición que casi nadie conoce: | había que saber de hechicería.",
  capas=[
   en(200, '<h2>El tribunal más alto del pueblo judío</h2>') + semicirculo(),
   en(330, p("una condición que casi nadie conoce:", 52, "opacity:.85")),
   en(430, he("וּבַעֲלֵי כְשָׁפִים", 120, ORO) + p("«conocedores de la hechicería»", 50, "margin-top:6px")),
  ]),
 dict(id="titulo", cap=None, voz=
  "Esto es Para comprender: lo oculto en las fuentes hebreas, leído en sus textos originales. | "
  "Entrega uno: el Sanedrín y la hechicería.",
  capas=[
   '<div class="centro">' + he("לְהָבִין וּלְהוֹרוֹת", 150, ORO) + '<h1 class="cinzel">PARA COMPRENDER</h1>' + p("<em>Lo oculto en las fuentes hebreas</em>", 62) + '<div class="esp"></div></div>',
   '<div class="abajo">Entrega 1 &nbsp;·&nbsp; El Sanedrín y la hechicería</div>',
  ]),
 dict(id="fuente", cap="Sanedrín 17a", voz=
  "Tratado Sanedrín, hoja diecisiete. Rabí Yojanán enumera las cualidades de los setenta y un jueces del Gran Sanedrín. | "
  "Hombres de estatura, de sabiduría, de buena presencia, de edad... | "
  "conocedores de la hechicería... | "
  "y que sepan setenta lenguas, para que el Sanedrín no tenga que oír por boca de un intérprete.",
  capas=[
   k("Talmud · Sanedrín 17a") + p("Rabí Yojanán: las cualidades de los 71 jueces", 50, "margin-top:24px") + f("Sanedrín 17a · Mishná Sanedrín 1:6"),
   en(330, p("de estatura &nbsp;·&nbsp; de sabiduría &nbsp;·&nbsp; de buena presencia &nbsp;·&nbsp; de edad", 50)),
   en(470, he("וּבַעֲלֵי כְשָׁפִים", 130, ORO) + p("<b>conocedores de la hechicería</b>", 54, "margin-top:4px")),
   en(770, p("y que sepan <span style='color:#d4aa4a'>setenta lenguas</span>,<br>para no oír por boca de un intérprete", 48, "line-height:1.35")),
  ]),
 dict(id="logica", cap=None, voz=
  "Fíjate en la lógica. Las setenta lenguas son para que ningún testigo tenga que pasar por un traductor. | "
  "La hechicería, por la misma razón: | "
  "un juez que no entiende lo que juzga depende de otro... y lo pueden engañar.",
  capas=[
   '<div class="dos" style="top:260px"><div><small>70 LENGUAS</small>para que ningún testigo<br>pase por un traductor</div><div style="opacity:0"></div></div>',
   '<div class="dos" style="top:260px"><div style="opacity:0"></div><div><small>HECHICERÍA</small>por la misma razón</div></div>',
   cita(700, "Un juez que no entiende lo que juzga depende de otro…<br>y lo pueden engañar.", "font-size:54px;color:#f6dc94"),
  ]),
 dict(id="regla", cap="La frontera: comprender, no hacer", voz=
  "Pero la Torá prohíbe la hechicería. ¿Cómo se estudia lo prohibido? | "
  "El Talmud lee el versículo: «no aprenderás a hacer». Y responde: | "
  "para hacer no aprendes; pero sí aprendes para comprender, y para enseñar. | "
  "Ésa es la frontera. Y es el nombre de esta serie.",
  capas=[
   en(150, p("La Torá prohíbe la hechicería.", 62) + p("¿Cómo se estudia lo prohibido?", 54, "opacity:.85;margin-top:10px")) + f("Devarim 18:9–10 · Sanedrín 68a · Shabat 75a"),
   en(400, he("לֹא תִלְמַד לַעֲשׂוֹת", 100, ORO) + p("«no aprenderás a hacer»", 48)),
   en(640, he("אֲבָל אַתָּה לָמֵד לְהָבִין וּלְהוֹרוֹת", 84, ORO) + p("«pero sí aprendes para comprender y para enseñar»", 48)),
   en(880, '<div class="cinzel" style="font-size:44px;color:#ede8dc">PARA COMPRENDER</div>'),
  ]),
 dict(id="rava", cap="El hombre que creó Rava", voz=
  "Primer caso. «Rava creó un hombre.» | "
  "Se lo envió a Rabí Zeira. Rabí Zeira le hablaba... y aquel no respondía. | "
  "Entonces le dijo: «Eres obra de uno de los sabios. Vuelve a tu polvo». | "
  "Es la raíz más antigua de la leyenda del Gólem.",
  capas=[
   k("Caso 1 · Sanedrín 65b") + en(240, he("רָבָא בְּרָא גַּבְרָא", 130, ORO) + p("«Rava creó un hombre»", 52)) + f("Sanedrín 65b"),
   en(560, p("Rabí Zeira le hablaba… y no respondía.", 50, "opacity:.9")),
   en(680, he("הֲדַר לְעַפְרָיךְ", 96, ORO) + p("«vuelve a tu polvo»", 48)),
   en(900, p("La raíz más antigua del <span style='color:#d4aa4a'>Gólem</span>", 46)),
  ]),
 dict(id="yanai", cap="La posadera", voz=
  "Segundo caso. Un viajero, Yanái, llega a una posada y pide agua. "
  "Le traen una mezcla de harina y agua... y ve que los labios de la mujer se mueven. | "
  "Derrama un poco: se convierte en escorpiones. | "
  "«Yo bebí de lo tuyo; bebe tú de lo mío.» Ella bebe... y se convierte en asna.",
  capas=[
   k("Caso 2 · Sanedrín 67b") + p("Yanái llega a una posada y pide agua.<br>Ve que los labios de la mujer se mueven.", 50, "margin-top:30px;line-height:1.4") + f("Sanedrín 67b"),
   en(470, he("הֲווֹ עַקְרַבֵּי", 110, ORO) + p("«y se volvió escorpiones»", 48)),
   cita(760, "«Yo bebí de lo tuyo; bebe tú de lo mío.»", "font-size:54px"),
  ]),
 dict(id="pepinos", cap="Los pepinos de Rabí Eliezer", voz=
  "Tercer caso. En su lecho de muerte, Rabí Eliezer cuenta que podía enseñar trescientas leyes sobre plantar pepinos por hechicería, "
  "y que nadie se las preguntó, salvo Akiva. | "
  "«Dije una palabra, y todo el campo se llenó de pepinos. | "
  "Dije otra, y se juntaron todos en un solo lugar.» | "
  "¿Y cómo lo hizo, si está prohibido? El Talmud lo pregunta ahí mismo. La respuesta: lo hizo para enseñar.",
  capas=[
   k("Caso 3 · Sanedrín 68a") + p("300 leyes sobre plantar pepinos por hechicería…<br>y nadie se las preguntó, salvo Akiva.", 50, "margin-top:30px;line-height:1.4") + f("Sanedrín 68a"),
   en(440, he("נִתְמַלְּאָה כׇּל הַשָּׂדֶה קִשּׁוּאִין", 84, ORO) + p("«todo el campo se llenó de pepinos»", 46)),
   en(640, he("נִתְקַבְּצוּ כּוּלָּן לְמָקוֹם אֶחָד", 84, ORO) + p("«se juntaron todos en un solo lugar»", 46)),
   en(860, p("¿Cómo, si está prohibido? &nbsp;→&nbsp; <span style='color:#d4aa4a'>lo hizo para enseñar</span>", 48)),
  ]),
 dict(id="giro", cap="La sabiduría que sí es obligatoria", voz=
  "Y en el tratado Shabat, justo después de «para comprender y para enseñar», el Talmud pasa a otra sabiduría. "
  "Ésta no sólo está permitida: es un precepto. | "
  "Calcular las estaciones y las constelaciones. | "
  "«Porque ésa es vuestra sabiduría y vuestro entendimiento a los ojos de los pueblos.»",
  capas=[
   k("Talmud · Shabat 75a") + p("Otra sabiduría: no sólo permitida, <span style='color:#d4aa4a'>obligatoria</span>.", 54, "margin-top:30px") + f("Shabat 75a · Devarim 4:6") + estrellas(30, 9),
   en(380, he("לְחַשֵּׁב תְּקוּפוֹת וּמַזָּלוֹת", 104, ORO) + p("calcular las estaciones y las constelaciones", 50)),
   cita(700, "«Porque ésa es vuestra sabiduría y vuestro entendimiento<br>a los ojos de los pueblos.»", "font-size:50px"),
  ]),
 dict(id="calendario", cap=None, voz=
  "La hechicería se estudia para desmontarla. El cálculo del cielo, para cumplirlo. | "
  "En Zohar Latinoamérica hicimos ese cálculo completo: | "
  "cada día del calendario hebreo, del año uno de la Creación al seis mil cuatro.",
  capas=[
   '<div class="dos" style="top:220px"><div><small>LA HECHICERÍA</small>se estudia para desmontarla</div><div><small>EL CIELO</small>se calcula para cumplir</div></div>',
   en(520, p("Zohar Latinoamérica hizo ese cálculo completo:", 50, "opacity:.9")),
   en(640, '<div class="cinzel" style="font-size:96px;color:#d4aa4a">2.192.942 días</div>' + p("del año 1 de la Creación al 6004", 50, "margin-top:8px")) + estrellas(24, 13),
  ]),
 # Los últimos segundos dejan libres los lados para la pantalla final de YouTube.
 dict(id="cierre", cap=None, cola=16, voz=
  "En la próxima entrega: tu carácter según el día de la semana en que naciste, en el Talmud. | "
  "El texto completo y el calendario están en zoharlatinoamerica punto site. Esto fue Para comprender: no para hacer... para comprender.",
  capas=[
   en(150, k("Próxima entrega") + p("Tu carácter según el día en que naciste", 60, "margin-top:16px") + p("Shabat 156a", 44, "opacity:.75")),
   en(560, '<div class="cinzel" style="font-size:58px;color:#d4aa4a">ZOHAR LATINOAMÉRICA</div>' + p("zoharlatinoamerica.site/para-comprender", 46, "margin-top:10px")),
  ]),
],
]

# ───────────────────────── Reel / Short (9:16) ─────────────────────────
def vt(top, cuerpo, extra=""): return f'<div class="t" style="top:{top}px;{extra}">{cuerpo}</div>'
def vcita(top, t, extra=""): return f'<div class="t cita" style="top:{top}px;{extra}">{t}</div>'
MARCA = vt(130, '<div class="cinzel" style="font-size:30px;color:#d4aa4a;opacity:.85">ZOHAR LATINOAMÉRICA</div>')
LIBRE_V = (60, 1020, 90, 1300)

REELS = {
 "Reel - Los jueces debian saber magia": [
  dict(id="r-gancho", cap=None, voz="Para ser juez del Sanedrín... había que saber de hechicería.",
   capas=[MARCA + vt(400, '<h2 style="font-size:92px">Para ser juez<br>había que saber<br><span style="color:#d4aa4a">MAGIA</span></h2>') + estrellas(18, 5, 1080, 1920, LIBRE_V)]),
  dict(id="r-fuente", cap=None, voz=
   "Lo dice el Talmud, en Sanedrín diecisiete. | "
   "¿Por qué? Por la misma razón que debían saber setenta lenguas: para que nadie los engañara.",
   capas=[MARCA + vt(330, he("וּבַעֲלֵי<br>כְשָׁפִים", 150, ORO + ";line-height:1.25") + p("«conocedores de la hechicería»", 50, "margin-top:10px")) + '<div class="t fuente">Talmud · Sanedrín 17a</div>',
          vcita(930, "…como las 70 lenguas:<br>para que nadie los engañara.", "font-style:normal;font-size:56px;color:#f6dc94")]),
  dict(id="r-pepinos", cap=None, voz=
   "Rabí Eliezer contaba que con una palabra llenó un campo de pepinos... y con otra los juntó en un solo lugar. | "
   "¿No estaba prohibido? El Talmud responde:",
   capas=[MARCA + vt(320, p("Con <span style='color:#d4aa4a'>una palabra</span>,<br>un campo lleno<br>de pepinos.", 76, "line-height:1.25")) + '<div class="t fuente">Sanedrín 68a</div>',
          vt(960, p("¿No estaba prohibido?", 64, "opacity:.9"))]),
  dict(id="r-regla", cap=None, voz="No aprendas para hacer. Aprende para comprender... y para enseñar.",
   capas=[MARCA + vt(360, he("לְהָבִין<br>וּלְהוֹרוֹת", 160, ORO + ";line-height:1.25") + p("«para comprender y para enseñar»", 52, "margin-top:12px")) + '<div class="t fuente">Sanedrín 68a</div>']),
  dict(id="r-final", cap=None, cola=1.5, voz="Para comprender: la nueva serie de Zohar Latinoamérica. El episodio completo, en el enlace.",
   capas=[MARCA + vt(400, '<div class="cinzel" style="font-size:84px;line-height:1.15">PARA<br>COMPRENDER</div>' + p("Lo oculto en las fuentes hebreas", 52, "margin-top:20px")) +
          vt(860, '<p style="font-size:48px">Episodio completo en el enlace</p><p style="font-size:42px;margin-top:22px;color:#d4aa4a">zoharlatinoamerica.site</p>')]),
 ],
}
