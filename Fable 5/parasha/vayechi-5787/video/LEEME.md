# Video de Vayeji 5787

| Archivo | Qué es |
|---|---|
| `NARRACION_parte_1.txt`, `_2.txt` | Texto para ElevenLabs (acentos y «Dsójar» puestos a propósito para la pronunciación) |
| `escenas.py` | Narración e imágenes, escena por escena. Aquí se corrige cualquier texto |
| `generar_voz.py` | Narración por la API de ElevenLabs |
| `montar.py` | Arma el video: coloca cada escena según las pausas del audio |

Los videos quedan en `Videos\Parasha Vayeji 5787`, fuera del repositorio.

## Pasos (en tu PC, PowerShell 7)

```powershell
cd "C:\Users\diosd\zivug\Zivug\zoharlatinoamerica.site\plataforma\Fable 5\parasha\vayechi-5787\video"
python generar_voz.py "C:\Users\diosd\Marketing y Tecnología\.env"
python montar.py "$HOME\Videos\Parasha Vayeji 5787\narracion_1.mp3" "$HOME\Videos\Parasha Vayeji 5787\narracion_2.mp3"
```

El primero genera la voz con la API de ElevenLabs (unos 5.550 créditos; no gasta si ya existe
`narracion_N_original.mp3`). El segundo monta el video: unos 7 minutos.

**Con «Harry Voice» desde la web de ElevenLabs** (por API exige plan Creator): genera
`NARRACION_parte_1.txt` y `NARRACION_parte_2.txt` por separado y pasa esos dos mp3 a `montar.py`.
Las escenas se colocan reconociendo las palabras; si algún punto es dudoso, lo avisa.

Salen `Vayeji 5787.mp4`, `Vayeji 5787.srt` (subtítulos) y `Vayeji 5787 - capitulos.txt`
(tiempos reales, para sustituir los de la descripción del guion).

Si cambias la narración en `escenas.py`: `python montar.py --textos`, borra los `narracion_*` y vuelve a generar el audio.

Al subir a YouTube: marcar «contenido alterado o sintético» y poner la pantalla final en los
últimos 15 segundos (los lados y el centro quedan libres).
