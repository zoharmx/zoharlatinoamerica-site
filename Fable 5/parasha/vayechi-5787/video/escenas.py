"""Vayeji 5787 · narración y escenas del video. Lo usa montar.py.

Cada escena: id, capítulo (o None), voz y capas.
En `voz`, cada «|» marca el momento en que aparece la capa siguiente:
una voz con N barras necesita N+1 capas.
Textos verificados contra la entrega publicada; el hebreo, contra Sefaria
(Miqra according to the Masorah; Talmud: ed. William Davidson) el 22-dic-2026.
"""

# Sólo para la voz sintética: cómo se escribe → cómo hay que leerlo.
PRONUNCIACION = [
    ("zoharlatinoamerica punto site", "Dsójar latinoamérica punto site"),
    ("Zohar", "Dsójar"), ("Vayeji", "Vayejí"), ("Yaakov", "Yaacóv"),
    ("Yosef", "Yoséf"), ("Yitzjak", "Yitsják"), ("Efraim", "Efráim"),
    ("Ishmael", "Ishmaél"), ("Esav", "Esáv"), ("Yirmiyahu", "Yirmiyáhu"),
    ("Bereshit", "Bereshít"), ("ve-nitjazek", "venitjazék"), ("Jazak", "Jazák"),
    ("jazak", "jazák"), ("pakod yifkod", "pakód yifkód"),
]

def k(t): return f'<div class="kicker">{t}</div>'
def f(t): return f'<div class="fuente">{t}</div>'
def he(t, px=84, extra=""): return f'<div class="he" style="font-size:{px}px;{extra}">{t}</div>'
def p(t, px=54, extra=""): return f'<p style="font-size:{px}px;{extra}">{t}</p>'

def rollo(antes, despues, hueco, marca=""):
    return (f'<div class="rollo">{antes}<span class="hueco {marca}" style="width:{hueco}em"></span>{despues}</div>')

VAYIGASH = ("ואתם עלו לשלום אל אביכם", "ויגש אליו יהודה ויאמר בי אדני")
VAYEJI = ("ויאחזו בה ויפרו וירבו מאד", "ויחי יעקב בארץ מצרים שבע עשרה שנה")

def manos(cruzadas):
    g, gr = "#d4aa4a", "#6f7894"
    if not cruzadas:
        return f'<svg class="manos" viewBox="0 0 1200 420"><g stroke="{gr}" stroke-width="5" stroke-dasharray="14 12"><path d="M300 90V320M900 90V320"/></g></svg>'
    return f'<svg class="manos" viewBox="0 0 1200 420"><g stroke="{g}" stroke-width="9" fill="none" stroke-linecap="round"><path d="M900 95C900 230 300 190 300 315"/><path d="M300 95C300 230 900 190 900 315" opacity=".55"/></g></svg>'

DATOS = [(11, 599), (12, 1084), (13, 232), (14, 1681), (15, 0), (16, 1801), (17, 0), (18, 607)]
def barras(que):
    s = ""
    for d, n in DATOS:
        ver = (que == "todas" and n and d != 16) or (que == "16" and d == 16) or (que == "nunca" and not n)
        v = "visible" if ver else "hidden"
        if n:
            c = "#d4aa4a" if d == 16 else "#66719a"
            cuerpo = f'<b>{n:,}'.replace(",", ".") + f'</b><i style="height:{int(400*n/1801)}px;background:{c}"></i>'
        else:
            cuerpo = '<b style="color:#e58a7b">nunca</b><i style="height:5px;background:#e58a7b"></i>'
        s += f'<div class="col" style="visibility:{v}">{cuerpo}<u>{d}</u></div>'
    return f'<div class="barras">{s}</div>'

def llamas(n, r, cx, cy, px):
    from math import cos, sin, pi
    s = ""
    for i in range(n):
        a = 2*pi*i/n - pi/2
        s += f'<circle cx="{cx+r*cos(a):.0f}" cy="{cy+r*sin(a):.0f}" r="{px*2.6}" fill="url(#h)"/><circle cx="{cx+r*cos(a):.0f}" cy="{cy+r*sin(a):.0f}" r="{px}" fill="#f6dc94"/>'
    return ('<svg class="lleno" viewBox="0 0 1920 1080"><defs><radialGradient id="h"><stop offset="0" stop-color="#d4aa4a" stop-opacity=".75"/>'
            f'<stop offset="1" stop-color="#d4aa4a" stop-opacity="0"/></radialGradient></defs>{s}</svg>')

# Cada parte se pega por separado en ElevenLabs (menos de 5.000 caracteres).
PARTES = [
[
 dict(id="gancho", cap="La parashá cerrada", voz=
  "En el rollo de la Torá, cada parashá está separada de la anterior por un espacio en blanco. | Todas, menos una. | "
  "La última parashá de Bereshit empieza pegada a la anterior, con el hueco de una sola letra. Los sabios dieron tres razones. | "
  "Y una de ellas tiene que ver con una frase que muchos dicen todos los días... en voz baja.",
  capas=[
   '<div style="position:absolute;top:150px;left:0;right:0">' + rollo(*VAYIGASH, 4.5, "suave") + '<div class="pierollo">Así empieza Vayigash</div></div>',
   '<div style="position:absolute;top:500px;left:0;right:0">' + rollo(*VAYEJI, .62, "oro") + '</div>',
   '<div style="position:absolute;top:690px;left:0;right:0"><div class="pierollo" style="color:#d4aa4a">Así empieza Vayeji: el hueco de una letra</div></div>',
   '<div style="position:absolute;bottom:120px;left:0;right:0;text-align:center">' + p("<em>«…en voz baja»</em>", 62, "color:#ede8dc") + '</div>',
  ]),
 dict(id="titulo", cap=None, voz=
  "Esta semana leemos Parashat Vayeji: la parashá cerrada. | Y con ella terminamos el libro de Bereshit.",
  capas=[
   '<div class="centro">' + he("פָּרָשַׁת וַיְחִי", 190, "color:#d4aa4a") + '<h1 class="cinzel">VAYEJI</h1>' + p("<em>La parashá cerrada</em>", 66) + '<div class="esp"></div></div>',
   '<div class="abajo">Bereshit 47:28 – 50:26 &nbsp;·&nbsp; Shabat 26 de diciembre de 2026 &nbsp;·&nbsp; 16 de Tevet 5787</div>',
  ]),
 dict(id="razones", cap="Las tres razones", voz=
  "El Midrash pregunta: ¿por qué esta parashá es la más cerrada de todas las de la Torá? | "
  "Primera respuesta: cuando murió Yaakov, se cerraron los ojos y el corazón de Israel, por el sufrimiento de la esclavitud que empezaba. | "
  "Segunda: Yaakov quiso revelar a sus hijos el final... y se le cerró. | "
  "Tercera: a Yaakov se le cerraron, por fin, todas las aflicciones del mundo.",
  capas=[
   k("La pregunta del Midrash") + '<h2 style="margin-top:36px">¿Por qué es la más cerrada?</h2>' + f("Rashi sobre Bereshit 47:28 · Bereshit Rabá 96:1"),
   '<div class="razon" style="top:400px"><b>1</b><span>Se cerraron <em>los ojos y el corazón</em> de Israel</span></div>',
   '<div class="razon" style="top:560px"><b>2</b><span>Quiso revelar <em>el final</em>, y se le cerró</span></div>',
   '<div class="razon" style="top:720px"><b>3</b><span>Se le cerraron <em>las aflicciones</em> del mundo</span></div>',
  ]),
 dict(id="setuma", cap=None, voz=
  "Cerrada, en hebreo, se dice setumá. | La misma palabra nombra el dolor que empieza y el dolor que termina. "
  "Para el padre se acaba una vida de huidas, de engaños y de duelos. Para los hijos, empieza el exilio. | "
  "Y la Torá no deja espacio entre las dos cosas.",
  capas=[
   '<div class="centro" style="padding-bottom:330px">' + he("סְתוּמָה", 210, "color:#d4aa4a") + p("<em>setumá</em> · cerrada", 54) + '</div>',
   '<div class="dos" style="top:650px"><div><small>Para el padre</small>el dolor que termina</div><div><small>Para los hijos</small>el dolor que empieza</div></div>',
   '<div style="position:absolute;top:640px;left:958px;width:4px;height:190px;background:#d4aa4a"></div>',
  ]),
 dict(id="zohar", cap=None, voz=
  "El Zohar abre la parashá con una línea en arameo: | «El corazón vio en profecía, en Egipto, que sus hijos estarían en muchos exilios, "
  "hasta aquí, y hasta el tiempo del fin del Mashíaj». | Los años más tranquilos de Yaakov fueron también los años en que supo lo que venía.",
  capas=[
   k("El Zohar") + he("לִבָּא חָמָא בִּנְבוּאָה, בְּמִצְרַיִם, דִּיהוֹן בְּנוֹהִי בְּכַמָּה גַּלָּוון", 80, "margin-top:90px;color:#d4aa4a;text-align:center;line-height:1.5") + f("Zohar, Vayejí 1:1"),
   '<div class="cita" style="top:480px">«El corazón vio en profecía, en Egipto, que sus hijos estarían en muchos exilios, hasta aquí y hasta el tiempo del fin del Mashíaj.»</div>',
   '<div class="cita" style="top:790px;color:#d4aa4a;font-style:normal;font-size:50px">Los años tranquilos en que supo lo que venía.</div>',
  ]),
 dict(id="diecisiete", cap=None, voz=
  "¿Cuántos años fueron? Diecisiete. | Diecisiete años tenía Yosef cuando su padre lo perdió. | "
  "Diecisiete años vive el padre junto al hijo recuperado. La Torá no lo subraya, pero los dos números están ahí: uno al principio de la historia, y otro al final.",
  capas=[
   k("«Y vivió Yaakov en la tierra de Egipto…»") + f("Bereshit 37:2 · 47:28"),
   '<div class="num" style="left:170px"><b>17</b>años tenía Yosef<br>cuando su padre lo perdió</div>',
   '<div class="num" style="right:170px"><b>17</b>años vivió Yaakov<br>junto al hijo recuperado</div>',
  ]),
 dict(id="manos", cap="Las manos cruzadas", voz=
  "Yaakov ya casi no ve. Yosef le trae a sus dos hijos, y los coloca con cuidado: | "
  "Menashé, el primogénito, frente a la mano derecha. Efraim, el menor, frente a la izquierda. | "
  "Entonces, el anciano cruza las manos. | La derecha cae sobre el menor. Rashi, siguiendo al Targum, explica: las movió a sabiendas, con sabiduría.",
  capas=[
   k("Las manos de Yaakov") + '<div class="par" style="top:250px"><span>izquierda</span><span>derecha</span></div>' + f("Bereshit 48:10–14 · Rashi y Targum"),
   '<div class="par nombres" style="top:745px"><span>Efraim<small>el menor</small></span><span>Menashé<small>el primogénito</small></span></div>' + '<div class="cajamanos">' + manos(False) + '</div>',
   '<div class="cajamanos">' + manos(True) + '</div>',
   '<div class="cita" style="top:240px;left:790px;right:790px;font-size:48px;color:#fff;background:#141b33;border:2px solid #b8922a;padding:14px 0;font-style:normal">a sabiendas</div>',
  ]),
 dict(id="lose", cap=None, voz=
  "Yosef intenta corregirlo: «No así, padre mío, porque éste es el primogénito». | Y Yaakov responde: «Lo sé, hijo mío... lo sé». | "
  "Años atrás, otro padre que no veía, Yitzjak, bendijo al menor creyendo que era el mayor. Yaakov bendice al menor, sabiéndolo. "
  "Sus ojos no ven... y ve más que el virrey de Egipto.",
  capas=[
   '<div class="cita" style="top:190px">«No así, padre mío, porque éste es el primogénito.»</div>' + f("Bereshit 48:18–19"),
   '<div style="position:absolute;top:350px;left:0;right:0;text-align:center">' + he("יָדַעְתִּי בְנִי יָדַעְתִּי", 140, "color:#d4aa4a") + p("«Lo sé, hijo mío, lo sé.»", 76, "margin-top:20px") + '</div>',
   '<div class="dos" style="top:760px"><div><small>Yitzjak</small>bendijo al menor sin saberlo</div><div><small>Yaakov</small>bendice al menor, sabiéndolo</div></div>',
  ]),
 dict(id="bendicion", cap=None, voz=
  "De ahí sale una bendición que se sigue diciendo cada viernes en la noche: | «Que Dios te haga como Efraim y como Menashé». | "
  "La Torá pone en boca de todos los padres el nombre de dos nietos nacidos en Egipto. | "
  "Este viernes, si tienes hijos, pon las manos sobre su cabeza, y bendícelos con estas palabras.",
  capas=[
   k("La bendición del viernes en la noche") + f("Bereshit 48:20"),
   '<div style="position:absolute;top:290px;left:0;right:0;text-align:center">' + he("יְשִׂמְךָ אֱלֹהִים כְּאֶפְרַיִם וְכִמְנַשֶּׁה", 118, "color:#d4aa4a") + p("«Que Dios te haga como Efraim y como Menashé.»", 66, "margin-top:36px") + '</div>',
   '<div style="position:absolute;top:640px;left:0;right:0;text-align:center">' + p("<em>Yesimjá Elohim ke-Efraim ve-ji-Menashé</em>", 46, "opacity:.85") + '</div>',
   '<div style="position:absolute;top:770px;left:0;right:0;text-align:center"><span class="boton">Este viernes, bendice a tus hijos</span></div>',
  ]),
],
[
 dict(id="reunanse", cap="La frase del Shemá que no escribió Moshé", voz=
  "Después, Yaakov llama a los doce: «Reúnanse, y les diré lo que les sucederá al final de los días». | "
  "Quiso revelar el final. Y en ese momento, dice Rashi, la Shejiná, la Presencia Divina, se apartó de él. | "
  "El Talmud cuenta qué pasó en ese silencio. Yaakov tuvo miedo. De Avraham había salido Ishmael. De Yitzjak, su padre, había salido Esav. ¿Y si también entre los suyos había algo roto?",
  capas=[
   k("Los doce, alrededor del padre") + he("הֵאָסְפוּ וְאַגִּידָה לָכֶם", 120, "color:#d4aa4a;text-align:center;margin-top:90px") + p("«Reúnanse, y les diré…»", 60, "text-align:center;margin-top:16px") + f("Bereshit 49:1 con Rashi · Pesajim 56a"),
   '<div class="cita" style="top:560px;font-style:normal">Quiso revelar el final,<br>y la Shejiná se apartó de él.</div>',
   '<div class="cita" style="top:770px;color:#d4aa4a">«Quizás hay en mi cama algo inválido…»</div>',
  ]),
 dict(id="shema", cap=None, voz=
  "Y los doce le respondieron: | «Shemá Israel: el Eterno es nuestro Dios, el Eterno es Uno. | "
  "Así como en tu corazón no hay más que Uno, así en nuestro corazón no hay más que Uno». | "
  "Entonces, Yaakov dijo: «Baruj shem kevod maljutó leolam vaed». Bendito el nombre de la gloria de Su reino, por siempre jamás.",
  capas=[
   llamas(12, 430, 960, 520, 15),
   '<div style="position:absolute;top:300px;left:0;right:0;text-align:center">' + he("שְׁמַע יִשְׂרָאֵל", 116, "color:#d4aa4a") + '</div>',
   '<div class="cita" style="top:490px;left:620px;right:620px;font-size:42px">«Así como en tu corazón<br>no hay más que Uno, así en nuestro<br>corazón no hay más que Uno.»</div>',
   '<div style="position:absolute;top:690px;left:0;right:0;text-align:center">' + he("בָּרוּךְ שֵׁם כְּבוֹד<br>מַלְכוּתוֹ לְעוֹלָם וָעֶד", 56, "line-height:1.3;color:#f6dc94") + '</div>',
  ]),
 dict(id="vozbaja", cap=None, voz=
  "Esa frase no está en la Torá. | Los sabios tenían un problema: ¿cómo decirla, si Moshé no la dijo? ¿Y cómo callarla, si la dijo Yaakov? | "
  "Establecieron decirla en voz baja. | Cada vez que la susurras después del Shemá, repites la respuesta de un padre que acaba de saber que sus doce hijos siguen siendo uno.",
  capas=[
   k("Pesajim 56a") + '<h2 style="margin-top:36px">Una frase que no está en la Torá</h2>',
   '<div class="dos" style="top:400px"><div><small>¿Decirla?</small>Moshé no la dijo</div><div><small>¿Callarla?</small>Yaakov sí la dijo</div></div>',
   '<div style="position:absolute;top:640px;left:0;right:0;text-align:center">' + p("Se dice <em style='color:#d4aa4a'>en voz baja</em>", 86) + '</div>',
   '<div class="cita" style="top:820px;font-size:46px">La respuesta de un padre a sus doce hijos.</div>',
  ]),
 dict(id="nomurio", cap="«Yaakov no murió»", voz=
  "Yaakov termina de bendecir, recoge los pies en la cama, y es reunido con su pueblo. | "
  "Pero Rashi nota que la Torá no usa con él la palabra «muerte». Y recuerda lo que enseñaron los sabios: «Yaakov, nuestro padre, no murió». | "
  "En el Talmud, Rav Najmán pregunta lo obvio: ¿y entonces lo lloraron, lo embalsamaron y lo enterraron en vano? | "
  "La respuesta sale de un versículo de Yirmiyahu: así como su descendencia está viva, también él está vivo. | Yaakov vive... mientras viven sus hijos.",
  capas=[
   k("El final de Yaakov") + f("Bereshit 49:33 con Rashi · Taanit 5b · Yirmiyahu 30:10"),
   '<div style="position:absolute;top:220px;left:0;right:0;text-align:center">' + he("יַעֲקֹב אָבִינוּ לֹא מֵת", 140, "color:#d4aa4a") + p("«Yaakov nuestro padre no murió.»", 64, "margin-top:20px") + '</div>',
   '<div class="cita" style="top:530px">«¿Y en vano lo lloraron, lo embalsamaron y lo enterraron?»</div>',
   '<div class="cita" style="top:640px;font-style:normal">Así como su descendencia está viva,<br>también él está vivo.</div>',
   '<div class="cita" style="top:830px;color:#d4aa4a;font-size:60px">Vive mientras viven sus hijos.</div>',
  ]),
 dict(id="yosef", cap="¿Estoy yo en lugar de Dios?", voz=
  "Muerto el padre, los hermanos vuelven a tener miedo. Diecisiete años después del abrazo, todavía no creen en el perdón. | "
  "Y Yosef les dice: «No teman. ¿Acaso estoy yo en lugar de Dios? | Ustedes pensaron contra mí el mal... Dios lo pensó para bien». | "
  "No les dice que no pasó nada. Lo que hicieron fue real. Y aun así, no fue la última palabra.",
  capas=[
   k("Yosef y sus hermanos") + f("Bereshit 50:15–20"),
   '<div style="position:absolute;top:240px;left:0;right:0;text-align:center">' + he("הֲתַחַת אֱלֹהִים אָנִי", 130, "color:#d4aa4a") + p("«¿Acaso estoy yo en lugar de Dios?»", 66, "margin-top:20px") + '</div>',
   '<div class="dos" style="top:570px"><div><small>Ustedes</small>pensaron el mal</div><div><small style="color:#f6dc94">Dios</small>lo pensó para bien</div></div>',
   '<div class="cita" style="top:810px">Fue real. Y no fue la última palabra.</div>',
  ]),
 dict(id="ciclo", cap="Sólo aquí: el dato del Gran Ciclo", voz=
  "Ahora, un dato que calculamos nosotros. Recorrimos los seis mil cuatro años de nuestro calendario hebreo. | "
  "Vayeji sólo puede caer en seis fechas del mes de Tevet. | La más frecuente es la de este año: el dieciséis. | "
  "Y hay dos fechas en medio que no ocurren jamás: el quince y el diecisiete. | "
  "La parashá de los diecisiete años... nunca cae en día diecisiete. No es un mensaje oculto: son las reglas del calendario. Y puedes comprobarlo tú mismo en nuestra página.",
  capas=[
   k("Sólo aquí · Gran Ciclo Hebreo") + '<h2 style="margin-top:30px;font-size:64px">¿En qué día de Tevet cae Vayeji?</h2>' + f("Años en cada fecha, de 6.004 (calendario hebreo fijo)"),
   barras("todas"), barras("16"), barras("nunca"),
   '<div style="position:absolute;top:128px;right:130px;font-size:34px;color:#d4aa4a">zoharlatinoamerica.site/metodologia</div>',
  ]),
 dict(id="ataud", cap="Jazak, jazak ve-nitjazek", voz=
  "Bereshit empezó con la creación del mundo, y termina con un ataúd en Egipto. | "
  "Pero también con una promesa. Yosef les dice: «pakod yifkod», Dios ciertamente los recordará. | El libro se cierra en el exilio... con una promesa en la boca.",
  capas=[
   k("Las últimas palabras de Bereshit") + '<div class="cita" style="top:230px;font-style:normal">Empezó con la creación del mundo.<br>Termina con un ataúd en Egipto.</div>' + f("Bereshit 50:24–26"),
   '<div style="position:absolute;top:450px;left:0;right:0;text-align:center">' + he("פָּקֹד יִפְקֹד", 170, "color:#d4aa4a") + p("«Dios ciertamente los recordará»", 64, "margin-top:16px") + '</div>',
   '<div class="cita" style="top:830px;font-size:48px">Una promesa en la boca.</div>',
  ]),
 dict(id="jazak", cap=None, voz=
  "Y al terminar el libro, la congregación responde en voz alta: | «Jazak, jazak, ve-nitjazek». Sé fuerte, sé fuerte, y nos fortaleceremos. | "
  "Frente a un final cerrado, la respuesta no es callar. Es fortalecernos juntos. | Esta semana, pregúntate: ¿a quién puedo bendecir, a sabiendas? ¿Y qué puedo fortalecer en mí, antes de abrir el libro de Shemot?",
  capas=[
   k("Al cerrar el libro"),
   '<div style="position:absolute;top:220px;left:0;right:0;text-align:center">' + he("חֲזַק חֲזַק וְנִתְחַזֵּק", 160, "color:#d4aa4a") + p("Sé fuerte, sé fuerte, y nos fortaleceremos", 62, "margin-top:24px") + '</div>',
   '<div class="cita" style="top:590px;font-style:normal">La respuesta no es callar, sino fortalecerse juntos.</div>',
   '<div class="cita" style="top:740px;color:#d4aa4a">¿A quién puedo bendecir, a sabiendas?<br>¿Qué puedo fortalecer en mí?</div>',
  ]),
 # Los últimos segundos dejan libres los lados para la pantalla final de YouTube.
 dict(id="cierre", cap=None, cola=16, voz=
  "El comentario completo, gratis, está en zoharlatinoamerica punto site. El enlace está en la descripción. "
  "Si es tu primera vez aquí, empieza por la lista «Empieza aquí: el Zohar en orden». | Shabat Shalom.",
  capas=[
   '<div style="position:absolute;top:110px;left:0;right:0;text-align:center"><div class="cinzel" style="font-size:58px;color:#d4aa4a">ZOHAR LATINOAMÉRICA</div>' + p("zoharlatinoamerica.site", 48, "margin-top:10px") + '</div>',
   '<div style="position:absolute;bottom:110px;left:0;right:0;text-align:center">' + he("שַׁבַּת שָׁלוֹם", 110, "color:#d4aa4a") + '</div>',
  ]),
],
]
