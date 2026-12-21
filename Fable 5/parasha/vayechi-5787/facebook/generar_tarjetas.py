"""Genera las 4 tarjetas de Facebook de Vayeji 5787 (1080x1350) con Chrome headless.

    python generar_tarjetas.py      # escribe 1-lunes.png … 4-viernes.png

Cifras del Gran Ciclo cruzadas contra gran_ciclo_hebreo.db el 20-dic-2026: 0 discrepancias.
"""
import os, subprocess, pathlib
AQUI = pathlib.Path(__file__).parent.resolve()
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
FUENTES = ('<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;1,400'
           '&family=Cinzel:wght@400;600;700&family=Source+Sans+3:wght@300;400;600'
           '&family=Frank+Ruhl+Libre:wght@500;700&display=swap" rel="stylesheet">')
BASE = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:'EB Garamond',serif;position:relative}
.marco{position:absolute;inset:36px;border:2px solid #b8922a;padding:70px 76px;display:flex;flex-direction:column}
.he{font-family:'Frank Ruhl Libre',serif;direction:rtl}
.kicker{font-family:'Cinzel',serif;letter-spacing:.22em;font-size:26px;color:#b8922a;text-transform:uppercase}
.pie{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-family:'Cinzel',serif;font-size:22px;letter-spacing:.12em;color:#b8922a}
.pie small{font-family:'Source Sans 3',sans-serif;letter-spacing:0;font-size:20px;opacity:.85}
.fuente{font-family:'Source Sans 3',sans-serif;font-size:22px;opacity:.8}
"""
OSCURO = "background:radial-gradient(ellipse at 50% 30%,#1a2340 0%,#12182e 60%,#0e0b07 100%);color:#ede8dc;"
CLARO = "background:#f7f2e8;color:#0e0b07;"

def pie(): return '<div class="pie"><span>ZOHAR LATINOAMÉRICA</span><small>Parashá Vayeji · 26 dic 2026</small></div>'

T = {}
T["1-lunes"] = (OSCURO, """
<div class="kicker">La pregunta de la semana</div>
<div class="he" style="font-size:190px;color:#d4aa4a;text-align:center;margin:70px 0 40px;line-height:1">וַיְחִי</div>
<h1 style="font-size:72px;line-height:1.12;font-weight:600;text-align:center">¿Por qué la última parashá de Bereshit empieza <em style="color:#d4aa4a">sin espacio</em>?</h1>
<p style="font-size:36px;line-height:1.45;text-align:center;margin-top:46px;opacity:.9">En el rollo de la Torá, entre una parashá y otra queda un espacio en blanco. Antes de Vayeji, apenas el de una letra.<br><br>Los sabios dan tres respuestas.<br><b style="color:#d4aa4a">El viernes, las tres.</b></p>
""" + pie())
T["2-martes"] = (CLARO, """
<div class="kicker" style="color:#7a1e1e">Un versículo · Bereshit 49:1</div>
<div class="he" style="font-size:58px;line-height:1.55;margin:54px 0 26px;color:#1a2340">וַיִּקְרָא יַעֲקֹב אֶל־בָּנָיו וַיֹּאמֶר הֵאָסְפוּ וְאַגִּידָה לָכֶם אֵת אֲשֶׁר־יִקְרָא אֶתְכֶם בְּאַחֲרִית הַיָּמִים</div>
<p style="font-size:38px;font-style:italic;line-height:1.4">«Reúnanse, y les diré lo que les sucederá al final de los días.»</p>
<div style="width:120px;height:2px;background:#b8922a;margin:46px 0"></div>
<p style="font-size:40px;line-height:1.42">Yaakov quiso revelar el fin, y la Presencia Divina se apartó de él. Temió que uno de sus hijos no fuera digno. Ellos respondieron: <b>«Shemá Israel»</b>. Y él dijo: <b>«Baruj shem kevod maljutó leolam vaed»</b>.</p>
<p style="font-size:40px;line-height:1.42;margin-top:24px;color:#7a1e1e">Por eso, dice el Talmud, esa frase se dice en voz baja.</p>
<p class="fuente" style="margin-top:30px">Pesajim 56a · Rashi sobre Bereshit 49:1</p>
""" + pie())

datos = [(11,599),(12,1084),(13,232),(14,1681),(15,0),(16,1801),(17,0),(18,607)]
mx = 1801
barras = ""
for d,n in datos:
    h = int(450*n/mx)
    if n == 0:
        barras += f'<div class="col"><div class="nunca">nunca</div><div class="b" style="height:4px;background:#7a1e1e"></div><div class="d">{d}</div></div>'
    else:
        color = "#d4aa4a" if d == 16 else "#5b6587"
        barras += f'<div class="col"><div class="n">{n:,}'.replace(",", ".") + f'</div><div class="b" style="height:{h}px;background:{color}"></div><div class="d"{" style=color:#d4aa4a" if d==16 else ""}>{d}</div></div>'
T["3-miercoles"] = (OSCURO, """
<style>.chart{display:flex;align-items:flex-end;gap:18px;height:540px;margin-top:20px;border-bottom:2px solid #b8922a55}
.col{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.b{width:100%;border-radius:6px 6px 0 0}.n{font-family:'Source Sans 3';font-size:24px;margin-bottom:8px}
.d{font-family:'Cinzel';font-size:34px;margin-top:12px;position:absolute;transform:translateY(58px)}.col{position:relative}
.nunca{font-family:'Source Sans 3';font-size:24px;color:#e07a6a;margin-bottom:8px;font-weight:600}</style>
<div class="kicker">Sólo aquí · Gran Ciclo Hebreo</div>
<h1 style="font-size:66px;line-height:1.1;font-weight:600;margin-top:28px">Vayeji sólo puede caer en <span style="color:#d4aa4a">6 fechas</span> de Tevet</h1>
<div class="chart">""" + barras + """</div>
<p style="font-size:32px;line-height:1.4;margin-top:80px">Este año cae el <b style="color:#d4aa4a">16 de Tevet</b>, la fecha más frecuente: 1.801 de 6.004 años. Nunca el 17, porque el 10 de Tevet nunca cae en Shabat.</p>
<p class="fuente" style="margin-top:18px">Calculado sobre los 6.004 años del calendario hebreo fijo · zoharlatinoamerica.site/metodologia</p>
""" + pie())
T["4-viernes"] = (OSCURO, """
<div class="kicker" style="text-align:center">Parashat · 16 de Tevet 5787</div>
<div class="he" style="font-size:120px;color:#d4aa4a;text-align:center;margin:80px 0 30px;line-height:1.1">פָּרָשַׁת וַיְחִי</div>
<h1 style="font-family:'Cinzel',serif;font-size:96px;font-weight:700;text-align:center;letter-spacing:.04em">VAYEJI</h1>
<p style="font-size:56px;font-style:italic;text-align:center;margin-top:18px">La parashá cerrada</p>
<div style="width:160px;height:2px;background:#b8922a;margin:60px auto"></div>
<p style="font-size:36px;text-align:center;line-height:1.5;opacity:.92">Bereshit 47:28 – 50:26<br>Haftará: Melajim I 2:1–12<br>Shabat 26 de diciembre de 2026</p>
<p style="font-family:'Cinzel',serif;font-size:34px;text-align:center;margin-top:60px;color:#d4aa4a;letter-spacing:.1em">Jazak, jazak venitjazek</p>
""" + pie())

for nombre, (fondo, cuerpo) in T.items():
    html = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">{FUENTES}<style>{BASE}</style></head><body style="{fondo}"><div class="marco">{cuerpo}</div></body></html>'
    f = AQUI / f"{nombre}.html"; f.write_text(html, encoding="utf-8")
    png = AQUI / f"{nombre}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--virtual-time-budget=6000", "--window-size=1080,1350", f"--screenshot={png}", f.as_uri()],
                   check=True, capture_output=True)
    f.unlink()
    print(png.name, png.stat().st_size // 1024, "KB")
