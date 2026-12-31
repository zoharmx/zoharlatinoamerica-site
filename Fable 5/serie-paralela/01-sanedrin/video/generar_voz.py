"""Narración del video y de los Reels con la API de ElevenLabs (mismos ajustes que Shemot 5787).

    python generar_voz.py "RUTA\\AL\\.env"

Lee la clave de ese archivo y no la guarda ni la imprime. Gasta créditos: no
regenera una parte cuyo «_original.mp3» ya existe (bórralo para rehacerla).
"""
import array, base64, json, pathlib, subprocess, sys, urllib.error, urllib.request
import montar as m

ETIQUETA = "Api_elevenlabs_1"
# «Harry Voice» (xxiw0mA1bkQqa9ueGbqF, la de Vayerá) es un clon profesional: por API exige plan Creator.
VOZ = "e5M9jCpYMuY35QX6WVCx"      # Harry Amateur (clon instantáneo, permitido en Starter)
AJUSTES = dict(stability=.65, similarity_boost=.75, style=.14, use_speaker_boost=True, speed=1.02)
TEMPO = .86      # este clon habla más rápido que la voz de Vayerá; se frena sin cambiar el tono

lineas = [l.strip() for l in pathlib.Path(sys.argv[1]).read_text(encoding="utf-8-sig").splitlines()]
clave = next(l for l in lineas[lineas.index(ETIQUETA):] if l.startswith("sk_"))
PAUSA_ESCENA, PAUSA_IDEA = .8, .3   # silencio que se añade: esta voz casi no respira

def acabar(nombre, parte):
    """nombre_original → nombre: más despacio y con pausas; los tiempos se ajustan igual."""
    crudo, mp3 = m.SALIDA / f"{nombre}_original.mp3", m.SALIDA / f"{nombre}.mp3"
    al = json.loads(crudo.with_suffix(".json").read_text(encoding="utf-8")); txt = "".join(al["characters"])
    I, F = ([x/TEMPO for x in al[c]] for c in ("character_start_times_seconds", "character_end_times_seconds"))
    HZ = 44100
    pcm = array.array("h", subprocess.run(["ffmpeg", "-v", "error", "-i", crudo, "-af", f"atempo={TEMPO}", "-ac", "1", "-ar", str(HZ), "-f", "s16le", "-"],
                                          capture_output=True, check=True).stdout)
    sal, ult, extra, pos, v, nuevo = array.array("h"), 0, 0.0, 0, HZ//50, []
    for ne, e in enumerate(parte):
        for q, s in enumerate(m.segmentos(e)):
            k = txt.index(m.para_voz(s), pos); pos = k + len(m.para_voz(s))
            if ne or q:
                # corta en los 20 ms más callados justo antes de la frase
                corte = min(range(int((I[k]-.45)*HZ), int((I[k]+.08)*HZ), v//2), key=lambda x: sum(map(abs, pcm[x:x+v]))) + v//2
                z = PAUSA_IDEA if q else PAUSA_ESCENA
                sal.extend(pcm[ult:corte]); sal.extend([0]*int(z*HZ)); ult = corte; extra += z
            nuevo.append((k, extra))
    sal.extend(pcm[ult:])
    for c, orig in (("character_start_times_seconds", I), ("character_end_times_seconds", F)):
        al[c] = [x + next((d for k, d in reversed(nuevo) if j >= k), 0) for j, x in enumerate(orig)]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(HZ), "-ac", "1", "-i", "-", "-b:a", "192k", mp3], input=sal.tobytes(), check=True)
    mp3.with_suffix(".json").write_text(json.dumps(al), encoding="utf-8")
    print(mp3.name, f"{m.dur(mp3):.1f} s")

m.SALIDA.mkdir(parents=True, exist_ok=True)
trabajos = m.todas()                     # narracion_1, narracion_2 (video) y reel_1, reel_2…
textos = {n: m.texto_parte(p) for n, p, _ in trabajos}
video = [n for n, _, f in trabajos if f == "h"]
for nombre, parte, _ in trabajos:
    crudo = m.SALIDA / f"{nombre}_original.mp3"
    if crudo.exists(): print(crudo.name, "ya existe: no gasto créditos"); acabar(nombre, parte); continue
    cuerpo = dict(text=textos[nombre], model_id="eleven_multilingual_v2", voice_settings=AJUSTES)
    if nombre in video:                  # las dos partes del video, cosidas entre sí
        k = video.index(nombre)
        if k > 0: cuerpo["previous_text"] = textos[video[k-1]][-300:]
        if k < len(video)-1: cuerpo["next_text"] = textos[video[k+1]][:300]
    pet = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOZ}/with-timestamps?output_format=mp3_44100_128",
                                 json.dumps(cuerpo).encode(), {"xi-api-key": clave, "Content-Type": "application/json"})
    try: r = json.load(urllib.request.urlopen(pet, timeout=280))
    except urllib.error.HTTPError as e: sys.exit(f"ElevenLabs respondió {e.code}: {e.read().decode()[:400].replace(clave, '***')}")
    crudo.write_bytes(base64.b64decode(r["audio_base64"]))
    crudo.with_suffix(".json").write_text(json.dumps(r["alignment"]), encoding="utf-8")
    acabar(nombre, parte)
