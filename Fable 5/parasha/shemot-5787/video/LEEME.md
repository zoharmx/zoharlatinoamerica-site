# Video y Reels de Shemot 5787

Hecho con la misma herramienta que el de Vayeji. Los videos quedan en
`Videos\Parasha Shemot 5787`, fuera del repositorio.

| Archivo | Qué es |
|---|---|
| `escenas.py` | Narración e imágenes, escena por escena, del video (16:9) y de los dos Reels (9:16). Aquí se corrige cualquier texto |
| `NARRACION_*.txt` | El texto exacto que se mandó a ElevenLabs (con «Dsójar», «Shemót» y demás acentos puestos a propósito) |
| `generar_voz.py` | Narración por la API de ElevenLabs, voz «Harry Amateur» |
| `montar.py` | Arma todo: coloca cada escena con los tiempos exactos que devuelve la API |

## Lo que sale

| Archivo | Para qué |
|---|---|
| `Shemot 5787.mp4` | YouTube, 16:9 |
| `Shemot 5787.srt` | Subtítulos en español para YouTube (Subtítulos → Subir archivo → «Con tiempos») |
| `Shemot 5787 - capitulos.txt` | Tiempos reales de los capítulos (ya están en `PARA PEGAR EN YOUTUBE.txt`) |
| `miniatura.png` | Miniatura 1280×720 |
| `Shemot 5787 - Reel 1 - Los diez nombres de Moshe.mp4` | Reel de Facebook/Instagram y Short de YouTube, 9:16, con subtítulos quemados |
| `Shemot 5787 - Reel 2 - El rey sin nombre.mp4` | El segundo Reel o Short |
| `PARA PEGAR EN YOUTUBE.txt` | Título, descripción con capítulos, comentario fijado y textos de los Reels |

## Rehacerlo (en tu PC, PowerShell 7)

```powershell
cd "C:\Users\diosd\zivug\Zivug\zoharlatinoamerica.site\plataforma\Fable 5\parasha\shemot-5787\video"
python montar.py --vista                # revisar las escenas como imágenes, sin gastar nada
python generar_voz.py "C:\Users\diosd\Marketing y Tecnología\.env"
python montar.py --miniatura --video --reels
```

`generar_voz.py` no gasta créditos si ya existe `<nombre>_original.mp3` en la carpeta de
videos. Si cambias la narración de una parte en `escenas.py`, borra sus `narracion_N*` o
`reel_N*` y vuelve a correrlo; `montar.py` se niega a montar un audio que ya no corresponde
al guion.

Al subir: marca «contenido alterado o sintético», porque la voz es un clon de ElevenLabs.
En el video largo, pon la pantalla final en los últimos 15 segundos: los lados y el centro
quedan libres.
