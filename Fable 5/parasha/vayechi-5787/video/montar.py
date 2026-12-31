"""Monta el video de la parashá a partir de escenas.py y del audio de la narración.

    python montar.py --textos                  # escribe NARRACION_parte_N.txt para ElevenLabs
    python montar.py --miniatura               # miniatura de YouTube, 1280x720
    python montar.py --borrador                # borrador con la voz Pablo de Windows
    python montar.py parte1.mp3 parte2.mp3     # video final con tu audio (en orden)

Necesita Python, ffmpeg y Chrome. Reconoce las palabras del audio para colocar
cada escena; no hace falta marcar tiempos a mano.
"""
import argparse, difflib, html, json, os, pathlib, re, subprocess, sys, tempfile, threading, unicodedata
from concurrent.futures import ThreadPoolExecutor
from escenas import PARTES, PRONUNCIACION

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).parent.resolve()
SALIDA = pathlib.Path.home() / "Videos" / "Parasha Vayeji 5787"
TMP = pathlib.Path(tempfile.gettempdir()) / "video-vayechi-5787"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
FPS = 30
MODELO = pathlib.Path.home() / ".cache" / "zl-whisper" / "ggml-base.bin"
CSS = """
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1920px;height:1080px;overflow:hidden;background:transparent}
body{font-family:'EB Garamond',serif;color:#ede8dc;position:relative}
.capa{position:absolute;inset:0;padding:110px 130px}
.he{font-family:'Frank Ruhl Libre',serif;direction:rtl;font-weight:500;line-height:1.2}
.cinzel{font-family:'Cinzel',serif;letter-spacing:.12em;font-weight:600}h1.cinzel{font-size:104px}
h2{font-size:78px;font-weight:600;line-height:1.1}
.kicker{font-family:'Cinzel',serif;letter-spacing:.18em;font-size:32px;color:#d4aa4a;text-transform:uppercase}
.fuente{position:absolute;left:130px;bottom:62px;font-family:'Source Sans 3',sans-serif;font-size:28px;opacity:.8}
.centro{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center}.esp{height:90px}
.abajo{position:absolute;left:0;right:0;bottom:120px;text-align:center;font-size:40px}
.cita{position:absolute;left:180px;right:180px;text-align:center;font-size:56px;font-style:italic;line-height:1.3}
.rollo{margin:0 auto;width:1560px;background:linear-gradient(#efe2c2,#e2d0a6);color:#1d1409;font-family:'Frank Ruhl Libre',serif;font-weight:700;direction:rtl;font-size:52px;padding:44px 40px;text-align:center;white-space:nowrap;box-shadow:0 12px 40px #0008}
.hueco{display:inline-block;height:1.05em;vertical-align:middle;margin:0 .06em}.suave{background:#1d140914}.oro{background:#c78f12}
.pierollo{text-align:center;font-size:40px;margin-top:24px}
.razon{position:absolute;left:130px;right:130px;display:flex;align-items:center;gap:44px;font-size:60px}.razon b{font-family:'Cinzel';font-size:84px;color:#d4aa4a;width:80px;text-align:center}.razon em{color:#d4aa4a}
.dos{position:absolute;left:180px;right:180px;display:flex}.dos>div{flex:1;text-align:center;font-size:56px;padding:0 30px}.dos small{display:block;font-family:'Cinzel';font-size:32px;letter-spacing:.12em;color:#d4aa4a;margin-bottom:14px}
.num{position:absolute;top:270px;width:720px;text-align:center;font-size:54px;line-height:1.3}.num b{display:block;font-family:'Cinzel';font-size:280px;line-height:1.1;color:#d4aa4a}
.par{position:absolute;left:360px;right:360px;display:flex}.par span{flex:1;text-align:center;font-size:46px;font-style:italic}.nombres span{font-size:76px;font-style:normal;color:#d4aa4a}.nombres small{display:block;font-size:40px;color:#ede8dc}
.cajamanos{position:absolute;top:320px;left:360px;width:1200px;height:420px}.manos,.lleno{width:100%;height:100%}.lleno{position:absolute;inset:0}
.boton{border:2px solid #d4aa4a;color:#d4aa4a;font-size:52px;padding:18px 54px}
.barras{position:absolute;left:200px;right:200px;top:330px;height:480px;display:flex;gap:34px;border-bottom:2px solid #b8922a66}
.col{flex:1;position:relative;display:flex;flex-direction:column;justify-content:flex-end;align-items:center}.col i{width:100%;border-radius:6px 6px 0 0}.col b{font-family:'Source Sans 3';font-size:38px;margin-bottom:8px}.col u{position:absolute;bottom:-76px;text-decoration:none;font-family:'Cinzel';font-size:46px}
"""
FUENTES = ('<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;1,400&family=Cinzel:wght@400;600;700'
           '&family=Source+Sans+3:wght@400;600&family=Frank+Ruhl+Libre:wght@500;700&display=block" rel="stylesheet">')


def corre(*a, **kw):
    r = subprocess.run([str(x) for x in a], capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
    if r.returncode:
        sys.exit(f"Falló {a[0]}:\n{r.stderr[-3000:]}")
    return r

def dur(f):
    return float(corre("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f).stdout)

def segmentos(e): return [s.strip() for s in e["voz"].split("|")]

def para_voz(t):
    for a, b in PRONUNCIACION: t = t.replace(a, b)
    return t

def comprobar():
    for parte in PARTES:
        for e in parte:
            assert len(segmentos(e)) == len(e["capas"]), f'{e["id"]}: barras y capas no cuadran'

def texto_parte(parte): return "\n\n".join(para_voz(" ".join(segmentos(e))) for e in parte) + "\n"

def textos():
    for i, parte in enumerate(PARTES, 1):
        t = texto_parte(parte)
        assert len(t) < 5000, f"parte {i}: {len(t)} caracteres"
        (AQUI / f"NARRACION_parte_{i}.txt").write_text(t, encoding="utf-8")
        print(f"NARRACION_parte_{i}.txt · {len(t)} caracteres · {len(t.split())} palabras")

def foto(nombre, cuerpo, transparente=True, tam="1920,1080"):
    d = TMP / "capas"; d.mkdir(parents=True, exist_ok=True)
    h, png = d / f"{nombre}.html", d / f"{nombre}.png"
    doc = f'<!DOCTYPE html><html lang="es"><meta charset="utf-8">{FUENTES}<style>{CSS}</style><body>{cuerpo}</body></html>'
    if png.exists() and h.exists() and h.read_text(encoding="utf-8") == doc: return png
    h.write_text(doc, encoding="utf-8")
    a = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--no-first-run",
         f"--user-data-dir={TMP/'perfil'/str(threading.get_ident())}", "--virtual-time-budget=8000", f"--window-size={tam}", f"--screenshot={png}"]
    if transparente: a.append("--default-background-color=00000000")
    corre(*a, h.as_uri(), timeout=90)
    return png

def capas():
    tareas = [(f'{e["id"]}-{i}', f'<div class="capa">{c}</div>') for pt in PARTES for e in pt for i, c in enumerate(e["capas"])]
    with ThreadPoolExecutor(6) as ex: list(ex.map(lambda t: foto(*t), tareas))
    print(len(tareas), "capas listas")

def miniatura():
    import shutil
    png = foto("miniatura", """<style>html,body{width:1280px;height:720px}</style><div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,#26325c 0%,#131a31 62%,#0b0d17 100%)"></div>
<div style="position:absolute;top:64px;left:-30px;right:-30px;height:190px;background:linear-gradient(#efe2c2,#dfcb9d);transform:rotate(-2deg);box-shadow:0 14px 40px #000a;display:flex;align-items:center;justify-content:center;direction:rtl;font:700 112px 'Frank Ruhl Libre';color:#1d1409;white-space:nowrap">וירבו מאד<span style="width:62px;height:140px;background:#d99a10;margin:0 10px"></span>ויחי יעקב</div>
<div style="position:absolute;left:0;right:0;top:318px;text-align:center;font:700 118px/1.05 'Cinzel';color:#fff">LA PARASHÁ<br><span style="color:#eebf4d">CERRADA</span></div>
<div style="position:absolute;left:0;right:0;bottom:34px;text-align:center;font:600 50px 'EB Garamond';color:#ede8dc">Vayeji · Zohar</div>""", False, "1280,720")
    SALIDA.mkdir(parents=True, exist_ok=True); shutil.copy(png, SALIDA / "miniatura.png"); print(SALIDA / "miniatura.png")

def fondo():
    """Fondo de 60 s en bucle: azul noche con polvo dorado que sube despacio."""
    import random
    sal = TMP / "fondo.mp4"
    if sal.exists(): return sal
    def polvo(n, r, o, sem):
        rnd = random.Random(sem); s = ""
        for _ in range(n):
            x, y, q, a = rnd.randrange(1920), rnd.randrange(1080), rnd.uniform(.5, 1)*r, rnd.uniform(.3, 1)*o
            for dy in (-1080, 0, 1080):
                s += f'<circle cx="{x}" cy="{y+dy}" r="{q:.1f}" fill="#e2bd62" opacity="{a:.2f}"/>'
        return f'<svg style="position:absolute;inset:0;filter:blur({r/3:.1f}px)" width="1920" height="1080">{s}</svg>'
    g = foto("fondo", '<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 35%,#1e2849 0%,#131a31 58%,#0b0d17 100%)"></div>', False)
    a, b = foto("polvo1", polvo(55, 2.2, .5, 1)), foto("polvo2", polvo(16, 6, .22, 2))
    corre("ffmpeg", "-y", "-loop", 1, "-framerate", FPS, "-i", g, "-loop", 1, "-framerate", FPS, "-i", a, "-loop", 1, "-framerate", FPS, "-i", b,
          "-filter_complex",
          "[1]split[a1][a2];[2]split[b1][b2];"
          "[0][a1]overlay=y='-mod(t*18,1080)':eval=frame[x];[x][a2]overlay=y='1080-mod(t*18,1080)':eval=frame[y];"
          "[y][b1]overlay=y='-mod(t*36,1080)':eval=frame[z];[z][b2]overlay=y='1080-mod(t*36,1080)':eval=frame,noise=alls=3:allf=t,format=yuv420p",
          "-t", 60, "-c:v", "h264_nvenc", "-cq", 18, "-g", 30, sal)
    return sal

def silencios(f):
    t = corre("ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=noise=-38dB:d=0.18", "-f", "null", "-").stderr
    return [(float(b)-float(d), float(b)) for b, d in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", t)]

def palabras_oidas(f, paso=90, cola=28):
    """(palabra, instante) reconocidas con whisper, que ya viene dentro de ffmpeg."""
    total = dur(f)
    def nombre(i): return f"salida-{os.getpid()}-{threading.get_ident()}-{i}.srt"
    def trozo(i):
        corre("ffmpeg", "-y", "-ss", i*paso, "-t", paso+4, "-i", pathlib.Path(f).resolve(), "-af",
              f"aresample=16000,whisper=model=ggml-base.bin:language=es:queue={cola}:destination={nombre(i)}:format=srt",
              "-f", "null", "-", cwd=MODELO.parent)
        tmp = MODELO.parent / nombre(i); txt = tmp.read_text(encoding="utf-8"); tmp.unlink()
        s = lambda x: sum(float(v)*m for v, m in zip(x.replace(",", ".").split(":"), (3600, 60, 1)))
        out = []
        for a, b, linea in re.findall(r"(\S+) --> (\S+)\n(.*)", txt):
            a, b, linea = i*paso+s(a), i*paso+s(b), linea.strip()
            for m in re.finditer(r"\w+", linea):
                x = a + (b-a)*m.start()/max(1, len(linea))
                if i*paso <= x < (i+1)*paso: out.append((normal(m.group()), x))
        return out
    with ThreadPoolExecutor(2) as ex: return [w for l in ex.map(trozo, range(int(total//paso)+1)) for w in l]

def normal(w):
    return "".join(c for c in unicodedata.normalize("NFD", w.lower()) if not unicodedata.combining(c))

def alinear(f, parte):
    """Instante en que empieza cada segmento: palabras reconocidas, ajustadas a la pausa más cercana."""
    exactos = pathlib.Path(f).with_suffix(".json")
    if exactos.exists():      # tiempos letra por letra que da la API (generar_voz.py)
        al = json.loads(exactos.read_text(encoding="utf-8")); t = "".join(al["characters"])
        if t.strip() != texto_parte(parte).strip(): sys.exit(f"{exactos.name}: el audio no corresponde al guion actual; hay que regenerarlo.")
        res, pos = [], 0
        for e in parte:
            for x in segmentos(e):
                pos = t.index(para_voz(x), pos); res.append(al["character_start_times_seconds"][pos]); pos += len(para_voz(x))
        return res, al["character_end_times_seconds"][pos-1]
    if not MODELO.exists():
        print("AVISO: falta el modelo de voz; coloco las escenas sólo por pausas (puede fallar varios segundos).")
        print("  Descárgalo de https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin a", MODELO)
        return alinear_pausas(f, parte)
    guion, inicios = [], []
    for e in parte:
        for s in segmentos(e):
            inicios.append(len(guion)); guion += [normal(w) for w in re.findall(r"\w+", s)]
    ancla = {}
    for paso, cola in ((90, 28), (70, 20), (110, 25)):   # el reconocimiento a veces pierde un trozo: se reintenta
        oidas = palabras_oidas(f, paso, cola)
        sm = difflib.SequenceMatcher(None, guion, [w for w, _ in oidas], autojunk=False)
        nueva = {b.a+k: oidas[b.b+k][1] for b in sm.get_matching_blocks() for k in range(b.size) if b.size > 1 or len(guion[b.a]) > 4}
        if len(nueva) > len(ancla): ancla = nueva
        if len(ancla) >= .8*len(guion): break
    cubre = len(ancla)/len(guion)
    print(f"{pathlib.Path(f).name}: reconocido el {cubre:.0%} de las palabras del guion")
    if cubre < .5: sys.exit("El audio no parece corresponder a esta parte del guion (¿orden cambiado?).")
    claves = sorted(ancla); pos = [0]
    for w in guion: pos.append(pos[-1] + len(w) + 1)
    metas = []
    for i in inicios:
        antes = [q for q in claves if q < i][-1:]; desp = [q for q in claves if q >= i][:1]
        if desp and desp[0] == i: x = ancla[i]
        elif antes and desp:
            a, b = antes[0], desp[0]; x = ancla[a] + (ancla[b]-ancla[a])*(pos[i]-pos[a])/(pos[b]-pos[a])
        else: x = ancla[(desp or antes)[0]]
        metas.append(x)
    res, fin = alinear_pausas(f, parte, metas)
    ids = [(e["id"], q) for e in parte for q in range(len(segmentos(e)))]
    for (e, q), r, x in list(zip(ids, res, metas))[1:]:
        if abs(r-x) > 1.5: print(f"  REVISAR {pathlib.Path(f).name} {int(r//60)}:{int(r%60):02}, escena «{e}», capa {q}: posible desfase de {abs(r-x):.1f} s")
    return res, fin

def alinear_pausas(f, parte, metas=None):
    """Programación dinámica sobre las pausas; `metas` son los instantes que dio el reconocimiento."""
    total = dur(f)
    segs = [(e["id"], i, s) for e in parte for i, s in enumerate(segmentos(e))]
    # peso ≈ duración hablada: letras más las pausas de la puntuación
    peso = [len(para_voz(s)) + 5*len(re.findall(r"[,:;]", s)) + 11*len(re.findall(r"[.?!]+", s)) for _, _, s in segs]
    sil = silencios(f)
    ini = sil[0][1] if sil and sil[0][0] < .05 else 0.0
    fin = sil[-1][0] if sil and total - sil[-1][1] < .3 else total
    cand = [(a, b) for a, b in sil if a > ini + .3 and b < fin]
    n = len(segs)
    if len(cand) < n - 1: sys.exit(f"{f}: sólo {len(cand)} pausas para {n} segmentos. ¿Es el audio correcto?")
    vel = (fin - ini) / sum(peso)
    acum = [0]
    for w in peso: acum.append(acum[-1] + w)
    def coste(j, desde, c):
        a, b = cand[c]; esp = peso[j-1]*vel; real = b - desde
        if real <= .3: return None
        escena = segs[j][1] == 0
        if metas:
            return .12*((real-esp)/(.18*esp+.35))**2 + min(abs(b-metas[j])/.4, 30) - (4 if escena else 2.5)*min(b-a, 1.2)
        return ((real-esp)/(.18*esp+.35))**2 + ((b-ini-acum[j]*vel)/6)**2*.15 - (6 if escena else 2.5)*min(b-a, 1.2)
    mejor = {}
    for c in range(len(cand)):
        v = coste(1, ini, c)
        if v is not None: mejor[c] = (v, None)
    camino = [mejor]
    for j in range(2, n):
        nuevo = {}
        for c in range(j-1, len(cand)):
            op = [(v + w, q) for q, (v, _) in camino[-1].items() if q < c and (w := coste(j, cand[q][1], c)) is not None]
            if op: nuevo[c] = min(op)
        camino.append(nuevo)
    def ultimo(c):
        esp = peso[-1]*vel; return ((fin-cand[c][1]-esp)/(.18*esp+.35))**2
    c = min(camino[-1], key=lambda q: camino[-1][q][0] + ultimo(q))
    corte = [c]
    for m in reversed(camino[1:]): corte.append(m[corte[-1]][1])
    return [ini] + [cand[c][1] for c in reversed(corte)], fin

def borrador():
    """Voz Pablo de Windows, con marcas exactas para medir el error de alinear()."""
    fs, marcas = [], []
    for i, parte in enumerate(PARTES, 1):
        wav, js, x = TMP / f"borrador{i}.wav", TMP / f"marcas{i}.json", TMP / f"borrador{i}.xml"
        TMP.mkdir(parents=True, exist_ok=True)
        cuerpo = ""
        for e in parte:
            for q, s in enumerate(segmentos(e)):
                cuerpo += f'<break time="{950 if q == 0 else 350}ms"/><mark name="{e["id"]}-{q}"/>' + html.escape(para_voz(s))
        x.write_text(f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="es-ES"><voice name="Microsoft Pablo">{cuerpo}</voice></speak>', encoding="utf-8")
        ps = f'''$ErrorActionPreference="Stop"; Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer
$m=[System.Collections.ArrayList]@(); $h={{param($o,$e) [void]$m.Add($e.AudioPosition.TotalSeconds)}}.GetNewClosure()
$s.add_BookmarkReached($h); $s.SetOutputToWaveFile('{wav}'); $s.SpeakSsml([IO.File]::ReadAllText('{x}')); $s.Dispose(); [IO.File]::WriteAllText('{js}', (ConvertTo-Json @($m)))'''
        corre("pwsh", "-NoProfile", "-Command", ps)
        fs.append(wav); m = json.loads(js.read_text(encoding="utf-8-sig"))
        # Windows cuenta estas marcas a 16 kHz en un wav de 22,05 kHz, y las da antes de la pausa.
        pausas = [1.03 if q == 0 else .45 for e in parte for q in range(len(segmentos(e)))]
        marcas.append([x*16000/22050 + z for x, z in zip(m, pausas)])
    return fs, marcas

def srt_t(t): return f"{int(t//3600):02}:{int(t//60%60):02}:{int(t%60):02},{int(t*1000%1000):03}"

def subtitulos(items):
    out, n = [], 0
    for ini, fin, texto in items:
        trozos, act = [], ""
        for w in texto.replace("...", "…").split():
            if act and (len(act)+len(w) > 78 or (len(act) > 34 and act[-1] in ".?!:;»…")): trozos.append(act); act = ""
            act = (act + " " + w).strip()
        trozos.append(act); tot = sum(map(len, trozos)); t = ini
        for z in trozos:
            d = (fin-ini)*len(z)/tot; n += 1
            if len(z) > 42:
                m = min((i for i, ch in enumerate(z) if ch == " "), key=lambda i: abs(i-len(z)/2)); z = z[:m] + "\n" + z[m+1:]
            out.append(f"{n}\n{srt_t(t)} --> {srt_t(t+d-.04)}\n{z}\n"); t += d
    return "\n".join(out)

def montar(audios, nombre):
    comprobar()
    if len(audios) != len(PARTES): sys.exit(f"Hacen falta {len(PARTES)} audios, en orden; llegaron {len(audios)}.")
    with ThreadPoolExecutor(3) as ex:
        fc = ex.submit(capas); al = [alinear(*z) for z in zip(audios, PARTES)]; fc.result()
    bg = fondo()
    escenas, subs, base = [], [], 0.0
    HUECO = .9
    for (ini, fin), parte in zip(al, PARTES):
        q = 0; des = base - ini[0] + .4
        for e in parte:
            s = segmentos(e); t = [x+des for x in ini[q:q+len(s)]]
            sig = [x+des for x in ini[q+1:q+len(s)+1]] + ([fin+des] if q+len(s) == len(ini) else [])
            for a, b, x in zip(t, sig, s): subs.append((a, b-.1, x))
            escenas.append([e, t]); q += len(s)
        base = fin + des + HUECO
        parte_fin = base
    total = parte_fin + PARTES[-1][-1].get("cola", 0)
    cortes = [0.0] + [t[0]-.35 for _, t in escenas[1:]] + [total]
    cf = [round(c*FPS) for c in cortes]
    TMP.joinpath("seg").mkdir(parents=True, exist_ok=True)
    def segmento(i):
        e, t = escenas[i]; a, b = cf[i]/FPS, cf[i+1]/FPS; L = b-a; off = a % 60
        sal = TMP / "seg" / f"{i:02}.mp4"
        cmd = ["ffmpeg", "-y", "-stream_loop", -1, "-i", bg]
        for q in range(len(t)): cmd += ["-framerate", FPS, "-i", TMP/"capas"/f'{e["id"]}-{q}.png']
        fl = f"[0]trim=start={off:.4f},setpts=PTS-STARTPTS[v0];"
        for q, x in enumerate(t):
            st = max(0, x-a-.15)
            fl += (f"[{q+1}]format=yuva420p,loop=loop=-1:size=1:start=0,trim=duration={L:.3f},fade=in:st={st:.3f}:d=0.6:alpha=1,fade=out:st={L-.35:.3f}:d=0.33:alpha=1[c{q}];"
                   f"[v{q}][c{q}]overlay=eof_action=pass[v{q+1}];")
        fl += f"[v{len(t)}]format=yuv420p[v]"
        corre(*cmd, "-filter_complex", fl, "-map", "[v]", "-frames:v", cf[i+1]-cf[i], "-r", FPS,
              "-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", 24, "-b:v", 0, "-g", 60, sal)
        return sal
    with ThreadPoolExecutor(4) as ex: segs = list(ex.map(segmento, range(len(escenas))))
    lista = TMP / "lista.txt"; lista.write_text("".join(f"file '{s.as_posix()}'\n" for s in segs), encoding="utf-8")
    SALIDA.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", 0, "-i", lista]; fl = ""; pos = 0.0
    for i, ((ini, fin), f) in enumerate(zip(al, audios)):
        cmd += ["-i", f]; d = pos + .4
        fl += f"[{i+1}:a]atrim=start={ini[0]:.3f}:end={fin+.35:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,adelay={int(d*1000)}:all=1[a{i}];"
        pos += .4 + (fin - ini[0]) + HUECO
    n = len(audios)
    fl += "".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,apad=whole_dur={total:.3f}[a]"
    mp4 = SALIDA / f"{nombre}.mp4"
    corre(*cmd, "-filter_complex", fl, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", mp4)
    (SALIDA / f"{nombre}.srt").write_text(subtitulos(subs), encoding="utf-8")
    caps = "\n".join(f"{int(c//60)}:{int(c%60):02} {e['cap']}" for (e, _), c in zip(escenas, cortes) if e["cap"])
    (SALIDA / f"{nombre} - capitulos.txt").write_text(caps + "\n", encoding="utf-8")
    print(caps); print(f"{mp4} · {dur(mp4):.1f} s")
    return al

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("audios", nargs="*"); ap.add_argument("--textos", action="store_true"); ap.add_argument("--borrador", action="store_true"); ap.add_argument("--miniatura", action="store_true")
    a = ap.parse_args()
    comprobar()
    if a.textos: textos()
    if a.miniatura: miniatura()
    if a.borrador:
        fs, marcas = borrador(); al = montar(fs, "BORRADOR Vayeji 5787 (voz de prueba)")
        for i, ((ini, _), m) in enumerate(zip(al, marcas), 1):
            err = [abs(x-y) for x, y in zip(ini, m)]
            print(f"parte {i}: {len(m)} marcas, error máx. {max(err):.2f} s, mayores de 0,5 s: {sum(x>.5 for x in err)}")
    elif a.audios: montar(a.audios, "Vayeji 5787")
