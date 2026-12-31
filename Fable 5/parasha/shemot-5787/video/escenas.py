"""Shemot 5787 · narración y escenas del video y de los Reels. Lo usa montar.py.

Cada escena: id, capítulo (o None), voz y capas.
En `voz`, cada «|» marca el momento en que aparece la capa siguiente:
una voz con N barras necesita N+1 capas.
Textos tomados de la entrega publicada (/parasha/shemot-5787/), que se verificó
contra Sefaria el 28-dic-2026; el hebreo de los versículos, contra Sefaria
(Miqra according to the Masorah, sin te'amim) el 29-dic-2026.
"""

# Sólo para la voz sintética: cómo se escribe → cómo hay que leerlo. Se aplica en orden.
PRONUNCIACION = [
    ("zoharlatinoamerica punto site", "Dsójar latinoamérica punto site"),
    ("Zohar", "Dsójar"), ("zohar", "dsójar"), ("Parashat", "Parashát"), ("Shemot", "Shemót"),
    ("Bereshit", "Bereshít"), ("Yaakov", "Yaacóv"), ("Yosef", "Yoséf"), ("Rashi", "Rashí"),
    ("Midrash", "Midrásh"), ("Miriam", "Miriám"), ("Yekutiel", "Yekutiél"), ("Avi Gedor", "Avi Guedór"),
    ("Bat-Yah", "Bat Yáh"), ("Tehilim", "Tehilím"), ("Ehyé asher Ehyé", "Ehyé ashér Ehyé"),
    ("leolam", "leolám"), ("lealem", "lealém"), ("Tevet", "Tevét"), ("Shevat", "Shevát"),
]

def k(t): return f'<div class="kicker">{t}</div>'
def f(t): return f'<div class="fuente">{t}</div>'
def he(t, px=84, extra=""): return f'<div class="he" style="font-size:{px}px;{extra}">{t}</div>'
def p(t, px=54, extra=""): return f'<p style="font-size:{px}px;{extra}">{t}</p>'
def en(top, cuerpo): return f'<div style="position:absolute;top:{top}px;left:0;right:0;text-align:center">{cuerpo}</div>'
def cita(top, t, extra=""): return f'<div class="cita" style="top:{top}px;{extra}">{t}</div>'
ORO = "color:#d4aa4a"

def estrellas(n, sem, w=1920, h=1080, libre=(330, 1590, 180, 900)):
    """Estrellas doradas de cuatro puntas, fuera del rectángulo central `libre` (x0, x1, y0, y1)."""
    import random
    r, s = random.Random(sem), ""
    while n:
        x, y = r.randrange(40, w-40), r.randrange(40, h-40)
        if libre[0] < x < libre[1] and libre[2] < y < libre[3]: continue
        q = r.uniform(5, 15); n -= 1
        s += (f'<path d="M{x} {y-q}L{x+q*.22} {y-q*.22}L{x+q} {y}L{x+q*.22} {y+q*.22}L{x} {y+q}L{x-q*.22} {y+q*.22}'
              f'L{x-q} {y}L{x-q*.22} {y-q*.22}Z" fill="#f2d68a" opacity="{r.uniform(.45, 1):.2f}"/>')
    return f'<svg style="position:absolute;inset:0" width="{w}" height="{h}">{s}</svg>'

def zarza(x, y, esc=1.0, sem=4):
    """Arbusto de espinas que arde, en SVG (sin imágenes generadas): ramas irregulares con púas y llamas desiguales."""
    import random, math
    r = random.Random(sem); ramas = llamas = ""
    for _ in range(26):                      # ramas torcidas que salen de una base ancha
        bx, a = r.uniform(-70, 70), r.uniform(-2.6, -.55)
        px, py, d = bx, 0.0, f"M{bx:.0f} 0"
        for _ in range(r.randint(3, 5)):
            a += r.uniform(-.45, .45); L = r.uniform(28, 52)
            nx, ny = px + L*math.cos(a), py + L*math.sin(a)
            d += f"L{nx:.0f} {ny:.0f}"
            s = r.choice((-1, 1))             # una púa en cada tramo
            ramas += f'<path d="M{nx:.0f} {ny:.0f}l{9*math.cos(a+s*1.1):.0f} {9*math.sin(a+s*1.1):.0f}" stroke="#5c3a18" stroke-width="3"/>'
            px, py = nx, ny
        ramas += f'<path d="{d}" stroke="#6b4420" stroke-width="{r.uniform(3, 6):.1f}" fill="none" stroke-linejoin="round"/>'
    for _ in range(22):                      # llamas de tamaños e inclinaciones distintas, encimadas
        ang = r.uniform(math.pi*1.05, math.pi*1.95); rad = r.uniform(20, 150)
        cx, cy = rad*math.cos(ang)*1.15, -40 + rad*math.sin(ang)*.85
        h, w, rot = r.uniform(60, 150), r.uniform(16, 34), r.uniform(-22, 22)
        llamas += (f'<path transform="translate({cx:.0f} {cy:.0f}) rotate({rot:.0f})" d="M0 0 C{-w} {-h*.3:.0f} {-w*.35:.0f} {-h*.7:.0f} {w*.15:.0f} {-h:.0f} '
                   f'C{w*.2:.0f} {-h*.62:.0f} {w} {-h*.35:.0f} 0 0Z" fill="url(#ll)" opacity="{r.uniform(.7, .95):.2f}"/>')
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;overflow:visible" width="10" height="10">'
            '<defs><linearGradient id="ll" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#c2560e"/><stop offset=".5" stop-color="#eaa52a"/>'
            '<stop offset="1" stop-color="#fbe7a6" stop-opacity=".25"/></linearGradient>'
            '<radialGradient id="aura"><stop offset="0" stop-color="#e9a92a" stop-opacity=".33"/><stop offset="1" stop-color="#e9a92a" stop-opacity="0"/></radialGradient></defs>'
            f'<g transform="scale({esc})"><ellipse cx="0" cy="-120" rx="300" ry="270" fill="url(#aura)"/>{ramas}{llamas}</g></svg>')

DATOS = [(18, 599), (19, 1084), (20, 232), (21, 1681), (22, 0), (23, 1801), (24, 0), (25, 607)]
def barras(que):
    s = ""
    for d, n in DATOS:
        ver = (que == "todas" and n and d != 23) or (que == "23" and d == 23) or (que == "nunca" and not n)
        v = "visible" if ver else "hidden"
        if n:
            c = "#d4aa4a" if d == 23 else "#66719a"
            cuerpo = f'<b>{n:,}'.replace(",", ".") + f'</b><i style="height:{int(400*n/1801)}px;background:{c}"></i>'
        else:
            cuerpo = '<b style="color:#e58a7b">nunca</b><i style="height:5px;background:#e58a7b"></i>'
        s += f'<div class="col" style="visibility:{v}">{cuerpo}<u>{d}</u></div>'
    return f'<div class="barras">{s}</div>'

DIEZ = ["Yéred", "Jéver", "Yekutiel", "Avi Gedor", "Avi Sojó", "Avi Zanóaj", "Toviá", "Shemayá", "Leví", "Moshé"]
def diez(cols=5, px=50):
    celdas = "".join(f'<span style="font-size:{px}px;{ORO if n == "Moshé" else "opacity:.9"};{"font-weight:600" if n == "Moshé" else ""}">{n}</span>' for n in DIEZ)
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:22px 10px;text-align:center">{celdas}</div>'

# ───────────────────────── Video de YouTube (16:9) ─────────────────────────
# Cada parte se manda por separado a ElevenLabs (menos de 5.000 caracteres).
PARTES = [
[
 dict(id="gancho", cap="Shemot: el libro de los nombres", voz=
  "El rey de Egipto no tiene nombre. | En todo el libro es sólo «el faraón»: un título. | "
  "Las que sí tienen nombre son dos mujeres que le desobedecieron: dos parteras. | "
  "Y el libro entero se llama así: Shemot... «nombres».",
  capas=[
   en(150, '<h2>El rey de Egipto no tiene nombre.</h2>'),
   en(290, p("<em>«el faraón»</em>: un título", 56, "opacity:.85")),
   en(440, he("שִׁפְרָה &nbsp;·&nbsp; פּוּעָה", 110, ORO) + p("Shifrá y Puá, las parteras", 48, "margin-top:8px")),
   en(730, he("שְׁמוֹת", 130, ORO) + p("<em>Shemot</em> · «nombres»", 48)),
  ]),
 dict(id="titulo", cap=None, voz=
  "Esta semana leemos Parashat Shemot: llamados por su nombre. | "
  "Empieza el libro del exilio... y empieza diciendo quién tiene nombre, y quién no.",
  capas=[
   '<div class="centro">' + he("פָּרָשַׁת שְׁמוֹת", 190, ORO) + '<h1 class="cinzel">SHEMOT</h1>' + p("<em>Llamados por su nombre</em>", 66) + '<div class="esp"></div></div>',
   '<div class="abajo">Shemot 1:1 – 6:1 &nbsp;·&nbsp; Shabat 2 de enero de 2027 &nbsp;·&nbsp; 23 de Tevet 5787</div>',
  ]),
 dict(id="estrellas", cap="Contados como estrellas", voz=
  "El libro empieza con una lista: «Y estos son los nombres de los hijos de Israel que vinieron a Egipto». "
  "Pero esa lista ya estaba en Bereshit. ¿Por qué repetirla? | "
  "Rashi responde: los contó en vida, y volvió a contarlos en su muerte, para mostrar cuánto los quiere. | "
  "Porque se los compara con las estrellas, que Dios saca por número... y a todas llama por su nombre.",
  capas=[
   k("Shemot 1:1") + he("וְאֵלֶּה שְׁמוֹת בְּנֵי יִשְׂרָאֵל", 104, "margin-top:40px;text-align:center;" + ORO)
   + p("«Y estos son los nombres de los hijos de Israel…»", 50, "text-align:center;margin-top:10px") + f("Shemot 1:1 · Bereshit 46:8–27 · Rashi · Yeshayahu 40:26"),
   cita(470, "Los contó en vida, y volvió a contarlos en su muerte:<br>para mostrar cuánto los quiere.", "font-style:normal;font-size:50px"),
   en(680, he("לְכֻלָּם בְּשֵׁם יִקְרָא", 96, ORO) + p("«a todas llama por su nombre»", 50, "margin-top:6px")) + estrellas(26, 3),
  ]),
 dict(id="multitud", cap=None, voz=
  "Una estrella no se cuenta como el grano en un granero. | Se la llama por su nombre. | "
  "El libro del exilio empieza diciendo que, en Egipto, nadie se iba a perder entre la multitud.",
  capas=[
   cita(250, "Una estrella no se cuenta como el grano en un granero."),
   en(440, p("Se la llama <span style='color:#d4aa4a'>por su nombre</span>.", 84)) + estrellas(34, 7),
   cita(700, "En Egipto, nadie se iba a perder entre la multitud.", "font-style:normal;color:#f6dc94"),
  ]),
 dict(id="zohar", cap=None, voz=
  "El Zohar abre esta parashá con un versículo de Daniel: | "
  "«Los sabios brillarán como el resplandor del firmamento... como las estrellas, por siempre jamás». | "
  "Resplandor, en hebreo, es zohar: es el versículo del que el propio libro toma su nombre. | "
  "Y unas líneas después, el Zohar dice que las doce tribus bajaron al exilio de Egipto con un resplandor que no alumbra.",
  capas=[
   k("El Zohar abre Shemot") + f("Zohar, Shemot 1:1 y 1:5 · Daniel 12:3"),
   en(220, he("וְהַמַּשְׂכִּלִים יַזְהִרוּ כְּזֹהַר הָרָקִיעַ", 88, ORO) + p("«Los sabios brillarán como el resplandor del firmamento…»", 48, "margin-top:12px")),
   en(470, he("זֹהַר", 150, "color:#f6dc94") + p("<em>zohar</em> · resplandor", 46)),
   cita(790, "Doce tribus bajaron a Egipto<br>con un resplandor que no alumbra.", "font-size:50px"),
  ]),
 dict(id="rey", cap="El rey que eligió no saber", voz=
  "«Y se levantó un rey nuevo sobre Egipto, que no conocía a Yosef». | "
  "El Talmud trae una discusión. Uno dice: era un rey nuevo de verdad. El otro dice: era el mismo rey, con decretos nuevos. | "
  "Y «no conocía a Yosef» quiere decir: se portó como uno que no lo conocía en absoluto. | "
  "Sabía muy bien quién había sido Yosef... y eligió no saberlo.",
  capas=[
   en(130, he("וַיָּקׇם מֶלֶךְ־חָדָשׁ עַל־מִצְרָיִם<br>אֲשֶׁר לֹא־יָדַע אֶת־יוֹסֵף", 80, ORO + ";line-height:1.35")
      + p("«Y se levantó un rey nuevo, que no conocía a Yosef»", 46, "margin-top:12px")) + f("Shemot 1:8 · Sotah 11a · Rashi"),
   '<div class="dos" style="top:500px"><div><small>Uno dice</small>un rey nuevo de verdad</div><div><small>El otro</small>el mismo, con decretos nuevos</div></div>',
   cita(700, "«Como uno que no lo conocía en absoluto.»", "font-size:50px"),
   en(810, p("Eligió no saber.", 76, ORO)),
  ]),
 dict(id="saber", cap=None, voz=
  "Así empieza el exilio: no con un ejército, sino con un olvido voluntario. Y la parashá lo dice tres veces. | "
  "Al principio, el rey que no conocía a Yosef. | Al final, el faraón frente a Moshé: «No conozco al Eterno». | "
  "Y en medio, cuando sube el clamor de los esclavos: «Y vio Dios a los hijos de Israel... y supo Dios». Rashi: no apartó de ellos Sus ojos. | "
  "El que no quiere saber, esclaviza. El que sabe, redime.",
  capas=[
   k("Un olvido voluntario") + f("Shemot 1:8 · 5:2 · 2:25 con Rashi"),
   '<div class="razon" style="top:230px"><b>1</b><span>El rey <em>no conocía</em> a Yosef</span></div>',
   '<div class="razon" style="top:380px"><b>2</b><span>«<em>No conozco</em> al Eterno»</span></div>',
   '<div class="razon" style="top:530px"><b>3</b><span>«Y <em>supo</em> Dios» <span class="he" style="font-size:64px;color:#d4aa4a;margin-right:24px">וַיֵּדַע אֱלֹהִים</span></span></div>',
   cita(790, "El que no quiere saber, esclaviza.<br>El que sabe, redime.", "font-style:normal;color:#f6dc94;font-size:52px"),
  ]),
 dict(id="parteras", cap="Las parteras tienen nombre", voz=
  "Y frente al rey sin nombre, dos mujeres con nombre: Shifrá y Puá. | "
  "Rashi, con el Talmud, dice quiénes eran: Shifrá es Yojéved, porque embellecía al recién nacido. "
  "Puá es Miriam, porque le hablaba y le susurraba al niño que lloraba. | "
  "«Y temieron las parteras a Dios... y dejaron vivir a los niños». | "
  "Las dos que se negaron a matar a los hijos ajenos fundaron, dice Rashi, las casas del sacerdocio, de los levitas y de la realeza.",
  capas=[
   k("Las parteras") + '<div class="par nombres" style="top:200px"><span class="he" style="font-size:110px">פּוּעָה<small style="font-family:EB Garamond;direction:ltr">Puá</small></span>'
   '<span class="he" style="font-size:110px">שִׁפְרָה<small style="font-family:EB Garamond;direction:ltr">Shifrá</small></span></div>' + f("Shemot 1:15–21 · Rashi · Sotah 11b"),
   '<div class="par" style="top:450px"><span>Miriam<br>le susurraba al niño</span><span>Yojéved<br>embellecía al recién nacido</span></div>',
   cita(650, "«Y temieron las parteras a Dios…»", "font-size:52px"),
   en(790, p("Sacerdocio &nbsp;·&nbsp; levitas &nbsp;·&nbsp; realeza", 62, ORO)),
  ]),
 dict(id="sinnombre", cap="Diez nombres y uno solo", voz=
  "El capítulo segundo empieza sin un solo nombre: un hombre, una mujer, un niño. | "
  "«Y vio que era bueno», y lo escondió tres meses. | "
  "¿Qué quiere decir «vio que era bueno»? Los sabios del Talmud responden: cuando nació Moshé, la casa entera se llenó de luz. | "
  "Como en la creación: «Y vio Dios la luz, que era buena».",
  capas=[
   k("Shemot 2:1–2") + en(200, p("un hombre &nbsp;·&nbsp; una mujer &nbsp;·&nbsp; un niño", 60, "opacity:.8")) + f("Shemot 2:1–2 · Sotah 12a · Bereshit 1:4"),
   en(330, he("וַתֵּרֶא אֹתוֹ כִּי־טוֹב הוּא", 92, ORO) + p("«Y vio que era bueno»", 48, "margin-top:6px")),
   en(560, he("נִתְמַלֵּא הַבַּיִת כּוּלּוֹ אוֹר", 86, "color:#f6dc94") + p("«la casa entera se llenó de luz»", 48, "margin-top:6px")),
   cita(820, "«Y vio Dios la luz, que era buena.»", "font-size:48px"),
  ]),
],
[
 dict(id="diez", cap=None, voz=
  "El Midrash cuenta que Moshé tuvo diez nombres. | "
  "Yéred, Jéver, Yekutiel, Avi Gedor, Avi Sojó, Avi Zanóaj, Toviá, Shemayá, Leví... y Moshé. | "
  "Y Dios le dijo: «De todos los nombres que te dieron, no te llamaré sino por el que te puso Bitiá, la hija del faraón». | "
  "«Y lo llamó Moshé, porque de las aguas lo saqué».",
  capas=[
   k("Los diez nombres de Moshé") + f("Vayikrá Rabá 1:3 · Shemot 2:10"),
   '<div style="position:absolute;top:220px;left:180px;right:180px">' + diez() + '</div>',
   cita(450, "«De todos los nombres que te dieron, no te llamaré sino por el que te puso Bitiá, la hija del faraón.»", "font-size:48px"),
   en(700, he("כִּי מִן־הַמַּיִם מְשִׁיתִהוּ", 92, ORO) + p("«porque de las aguas lo saqué»", 48, "margin-top:6px")),
  ]),
 dict(id="batya", cap=None, voz=
  "Y a ella, el Midrash le da un nombre nuevo. | "
  "Moshé no era tu hijo, y lo llamaste tu hijo. Tampoco tú eres Mi hija... y te llamo Mi hija: | "
  "Bat-Yah. Hija de Dios. | "
  "El nombre que dura es el que puso una extranjera que se metió al río a salvar a un niño que no era suyo.",
  capas=[
   k("La hija del faraón") + f("Vayikrá Rabá 1:3"),
   cita(220, "«Moshé no era tu hijo, y lo llamaste tu hijo.<br>Tampoco tú eres Mi hija, y te llamo Mi hija.»", "font-size:52px"),
   en(470, he("בִּתְיָה", 160, ORO) + p("<em>Bat-Yah</em> · «hija de Dios»", 56)),
   cita(800, "El nombre que dura lo puso una extranjera.", "font-style:normal;color:#f6dc94;font-size:52px"),
  ]),
 dict(id="zarza", cap="La zarza", voz=
  "Moshé crece en el palacio, y sale a ver las cargas de sus hermanos. Años después, apacienta un rebaño en el desierto. | "
  "Y ve una zarza que arde en el fuego... y no se consume. | "
  "¿Por qué una zarza, y no otro árbol? Rashi responde con un versículo de Tehilim: «Con él estoy Yo en la angustia». | "
  "Dios no habla desde un cedro. Habla desde un arbusto de espinas, porque Su pueblo está entre espinas.",
  capas=[
   k("En el desierto") + f("Shemot 2:11 · 3:1–2 · Rashi · Tehilim 91:15"),
   zarza(1500, 760, 1.25) + '<div style="position:absolute;top:240px;left:130px;width:1080px;text-align:center">'
   + he("וְהַסְּנֶה אֵינֶנּוּ אֻכָּל", 100, ORO) + p("«y la zarza no se consumía»", 50, "margin-top:8px") + '</div>',
   '<div class="cita" style="top:520px;left:130px;right:auto;width:1080px">«Con él estoy Yo en la angustia.»</div>',
   '<div class="cita" style="top:740px;left:130px;right:auto;width:1080px;font-style:normal;color:#f6dc94;font-size:50px">Desde un arbusto de espinas,<br>porque Su pueblo está entre espinas.</div>',
  ]),
 dict(id="moshe", cap=None, voz=
  "Moshé dice: «Me desviaré, y veré esta gran visión». | "
  "Y sólo cuando Dios ve que se desvió para mirar, lo llama: | "
  "«Moshé, Moshé». Y él responde: «Heme aquí». | "
  "Lo llama por su nombre, dos veces. El nombre que le puso Bitiá.",
  capas=[
   cita(170, "«Me desviaré, y veré esta gran visión.»") + f("Shemot 3:3–4"),
   cita(330, "Sólo cuando se desvió para mirar…", "font-size:46px;opacity:.85"),
   en(450, he("מֹשֶׁה מֹשֶׁה", 150, ORO) + p("«Moshé, Moshé» — «Heme aquí»", 54, "margin-top:4px")),
   en(800, p("El nombre que le puso Bitiá.", 58, "color:#f6dc94")),
  ]),
 dict(id="nombre", cap="«¿Cuál es Su nombre?»", voz=
  "Entonces Moshé pregunta lo que van a preguntar los esclavos: ¿cuál es Su nombre? | "
  "Y la respuesta es: «Ehyé asher Ehyé». Seré el que seré. | "
  "El Talmud lo explica: «Ve y diles: Yo estuve con ustedes en esta esclavitud... y estaré con ustedes en la esclavitud de los reinos». | "
  "El nombre que Dios da en el exilio no describe lo que Él es. Promete dónde va a estar.",
  capas=[
   k("«¿Cuál es Su nombre?»") + f("Shemot 3:13–14 · Berajot 9b · Rashi"),
   en(200, he("אֶהְיֶה אֲשֶׁר אֶהְיֶה", 140, ORO) + p("<em>Ehyé asher Ehyé</em> · «Seré el que seré»", 54, "margin-top:4px")),
   cita(520, "«Yo estuve con ustedes en esta esclavitud,<br>y estaré con ustedes en la esclavitud de los reinos.»", "font-size:48px"),
   cita(780, "No describe lo que Él es.<br>Promete dónde va a estar.", "font-style:normal;color:#f6dc94;font-size:52px"),
  ]),
 dict(id="ocultar", cap=None, voz=
  "Y en el versículo siguiente: «Éste es Mi nombre para siempre». | "
  "Para siempre, leolam, está escrito sin la letra vav, y se puede leer lealem: para ocultar. | "
  "El Talmud lo resuelve: no como Me escriben Me leen. El Nombre se escribe de un modo... y se pronuncia de otro.",
  capas=[
   en(170, he("זֶה־שְּׁמִי לְעֹלָם", 120, ORO) + p("«Éste es Mi nombre para siempre»", 52, "margin-top:4px")) + f("Shemot 3:15 · Pesajim 50a · Rashi"),
   '<div class="dos" style="top:470px"><div><small>Se lee</small><em>le-olam</em> · para siempre</div><div><small>Puede leerse</small><em>le-alem</em> · para ocultar</div></div>',
   cita(740, "Se escribe de un modo,<br>y se pronuncia de otro.", "font-style:normal;color:#f6dc94"),
  ]),
 dict(id="ciclo", cap="Sólo aquí: el dato del Gran Ciclo", voz=
  "Ahora, un dato que calculamos nosotros, recorriendo los seis mil cuatro años del calendario hebreo. | "
  "Shemot sólo puede caer en seis fechas del mes de Tevet. | La más frecuente es la de este año: el veintitrés. | "
  "Y hay dos fechas en medio que no ocurren jamás: el veintidós y el veinticuatro. | "
  "La razón: el primero de Shevat nunca cae en domingo ni en viernes. Y este año, además, Shemot bendice el mes de Shevat, "
  "algo que sólo pasa en dos mil cuatrocientos ocho de esos seis mil cuatro años. Puedes comprobarlo tú mismo en nuestra página.",
  capas=[
   k("Sólo aquí · Gran Ciclo Hebreo") + '<h2 style="margin-top:30px;font-size:64px">¿En qué día de Tevet cae Shemot?</h2>' + f("Años en cada fecha, de 6.004 (calendario hebreo fijo)"),
   barras("todas"), barras("23"), barras("nunca"),
   '<div style="position:absolute;top:128px;right:130px;font-size:34px;color:#d4aa4a">zoharlatinoamerica.site/metodologia</div>',
  ]),
 dict(id="ahora", cap="«Ahora verás»", voz=
  "La parashá de los nombres termina en el peor momento. El faraón endurece el trabajo, y Moshé le reclama a Dios: | "
  "«¿Por qué has hecho mal a este pueblo? ¿Para qué me enviaste?». | "
  "Y la respuesta no es una explicación. Es una palabra: atá. Ahora. | "
  "«Ahora verás lo que haré al faraón».",
  capas=[
   k("El final de la parashá") + f("Shemot 5:22 – 6:1"),
   en(210, he("לָמָה הֲרֵעֹתָה לָעָם הַזֶּה", 96, "opacity:.9") + p("«¿Por qué has hecho mal a este pueblo?»", 52, "margin-top:6px")),
   en(440, he("עַתָּה", 190, ORO) + p("<em>atá</em> · ahora", 54)),
   cita(820, "«Ahora verás lo que haré al faraón.»", "font-size:52px"),
  ]),
 dict(id="pregunta", cap=None, voz=
  "Esta semana, pregúntate: ¿por qué nombre me llaman a mí? | "
  "¿Y a quién, que nadie nombra, puedo llamar yo por su nombre?",
  capas=[
   cita(330, "¿Por qué nombre me llaman a mí?", "font-style:normal;font-size:64px"),
   cita(520, "¿Y a quién, que nadie nombra,<br>puedo llamar yo por su nombre?", "color:#d4aa4a;font-size:60px") + estrellas(22, 11),
  ]),
 # Los últimos segundos dejan libres los lados para la pantalla final de YouTube.
 dict(id="cierre", cap=None, cola=16, voz=
  "El comentario completo, gratis, está en zoharlatinoamerica punto site; el enlace está en la descripción. "
  "Si es tu primera vez aquí, empieza por la película del canal. | Shabat Shalom.",
  capas=[
   '<div style="position:absolute;top:110px;left:0;right:0;text-align:center"><div class="cinzel" style="font-size:58px;color:#d4aa4a">ZOHAR LATINOAMÉRICA</div>' + p("zoharlatinoamerica.site", 48, "margin-top:10px") + '</div>',
   '<div style="position:absolute;bottom:110px;left:0;right:0;text-align:center">' + he("שַׁבַּת שָׁלוֹם", 110, ORO) + '</div>',
  ]),
],
]

# ───────────────────────── Reels / Shorts (9:16) ─────────────────────────
# 1080×1920. El contenido va entre y≈240 y y≈1250: abajo van los subtítulos quemados
# (los Reels se ven sin sonido) y los botones de Instagram/Facebook; arriba, el nombre de la cuenta.
def vt(top, cuerpo, extra=""): return f'<div class="t" style="top:{top}px;{extra}">{cuerpo}</div>'
def vcita(top, t, extra=""): return f'<div class="t cita" style="top:{top}px;{extra}">{t}</div>'
MARCA = vt(130, '<div class="cinzel" style="font-size:30px;color:#d4aa4a;opacity:.85">ZOHAR LATINOAMÉRICA</div>')
def final(t):
    return (vt(300, he("שְׁמוֹת", 190, ORO) + p("Shemot · el libro de los nombres", 52)) +
            vt(760, f'<p style="font-size:50px">{t}</p><p style="font-size:44px;margin-top:26px;color:#d4aa4a">zoharlatinoamerica.site</p>'))

REELS = {
 "Reel 1 - Los diez nombres de Moshe": [
  dict(id="r1-pregunta", cap=None, voz="¿Sabías que, según el Midrash, Moshé tuvo diez nombres?",
   capas=[MARCA + vt(420, '<h2 style="font-size:96px">Los diez nombres<br>de <span style="color:#d4aa4a">Moshé</span></h2>') + estrellas(18, 5, 1080, 1920, (60, 1020, 90, 1300))]),
  dict(id="r1-lista", cap=None, voz="Yéred, Jéver, Yekutiel, Avi Gedor, Avi Sojó, Avi Zanóaj, Toviá, Shemayá, Leví... y Moshé.",
   capas=[MARCA + vt(330, diez(2, 64)) + f'<div class="t fuente">Vayikrá Rabá 1:3</div>']),
  dict(id="r1-rio", cap=None, voz=
   "Pero el nombre que quedó lo puso una mujer que no era su madre, ni era de su pueblo: la hija del faraón, que lo sacó del río. | "
   "«Y lo llamó Moshé, porque de las aguas lo saqué».",
   capas=[MARCA + vcita(300, "Lo puso una mujer que no era su madre,<br>ni era de su pueblo."),
          vt(720, he("כִּי מִן־הַמַּיִם<br>מְשִׁיתִהוּ", 110, ORO + ";line-height:1.3") + p("«porque de las aguas lo saqué»", 50, "margin-top:10px")) + '<div class="t fuente">Shemot 2:10</div>']),
  dict(id="r1-dios", cap=None, voz=
   "Y Dios le dijo a Moshé: «De todos los nombres que te dieron, no te llamaré sino por el que te puso ella». | "
   "Y a ella le dio un nombre nuevo: Bitiá. Bat-Yah: hija de Dios. | "
   "Porque Moshé no era su hijo... y ella lo llamó su hijo.",
   capas=[MARCA + vcita(280, "«De todos los nombres que te dieron, no te llamaré sino por el que te puso ella.»", "font-size:54px"),
          vt(720, he("בִּתְיָה", 170, ORO) + p("<em>Bat-Yah</em> · «hija de Dios»", 58)),
          vcita(1080, "No era su hijo, y lo llamó su hijo.", "font-style:normal;color:#f6dc94;font-size:52px")]),
  dict(id="r1-final", cap=None, cola=1.5, voz="Esta semana leemos Shemot: el libro de los nombres. El comentario completo está en el enlace.",
   capas=[final("El comentario completo,<br>gratis, en el enlace")]),
 ],
 "Reel 2 - El rey sin nombre": [
  dict(id="r2-rey", cap=None, voz="El rey de Egipto no tiene nombre. | En todo el libro es sólo «el faraón»: un título.",
   capas=[MARCA + vt(380, '<h2 style="font-size:100px">El rey<br>sin nombre</h2>'),
          vt(800, p("<em>«el faraón»</em>: un título", 62, "opacity:.9"))]),
  dict(id="r2-parteras", cap=None, voz=
   "Las que sí tienen nombre son dos parteras que le desobedecieron: Shifrá y Puá. | "
   "El rey les ordenó matar a los niños. «Y temieron las parteras a Dios... y dejaron vivir a los niños».",
   capas=[MARCA + vt(330, he("שִׁפְרָה", 140, ORO) + p("Shifrá", 54) + he("פּוּעָה", 140, ORO + ";margin-top:30px") + p("Puá", 54)),
          vcita(1010, "«Y temieron las parteras a Dios…»", "font-size:56px") + '<div class="t fuente">Shemot 1:15–17</div>']),
  dict(id="r2-olvido", cap=None, voz=
   "Según una opinión del Talmud, no era un rey nuevo: era el mismo, con decretos nuevos. | "
   "Sabía muy bien quién había sido Yosef... y eligió no saberlo.",
   capas=[MARCA + vt(300, he("אֲשֶׁר לֹא־יָדַע<br>אֶת־יוֹסֵף", 110, ORO + ";line-height:1.3") + p("«que no conocía a Yosef»", 52, "margin-top:10px")) + '<div class="t fuente">Shemot 1:8 · Sotah 11a</div>',
          vt(860, p("Eligió <span style='color:#d4aa4a'>no saber</span>.", 92))]),
  dict(id="r2-exilio", cap=None, voz=
   "Así empieza el exilio: no con un ejército, sino con un olvido. | "
   "Y el libro entero se llama así: Shemot... «nombres».",
   capas=[MARCA + vcita(340, "No con un ejército,<br>sino con un olvido.", "font-style:normal;font-size:66px"),
          vt(720, he("שְׁמוֹת", 200, ORO) + p("«nombres»", 60))]),
  dict(id="r2-final", cap=None, cola=1.5, voz="Esta semana leemos Shemot. El comentario completo, gratis, está en el enlace.",
   capas=[final("El comentario completo,<br>gratis, en el enlace")]),
 ],
}
