# Serie «Para comprender» (martes)

Lo oculto en las fuentes hebreas, leído en sus textos originales, con la regla
de Sanedrín 68a: «para hacer no aprendes; pero sí aprendes para comprender y
para enseñar». Nunca recetas; toda cita verificada en Sefaria, como la parashá.

Una carpeta por entrega, `NN-<tema>/`, con:

- `GUION.md`: guion, calendario de la semana, textos del Reel y de Facebook, y las correcciones encontradas al verificar.
- `PARA PEGAR EN YOUTUBE Y REDES.txt`: título, descripción con los capítulos reales, comentario fijado y textos del Reel.
- `video/`: la herramienta copiada de `parasha/shemot-5787/video/` (ver su LEEME.md):
  `python montar.py --textos | --vista | --miniatura`,
  `python generar_voz.py "<ruta al .env>"` (gasta créditos de ElevenLabs; la clave se lee del archivo y nunca se imprime ni se guarda),
  `python montar.py --video --reels`.

La página web va en `/para-comprender/<slug>-5787/`. El slug termina en -5787 porque así lo exigen los comentarios (`assets/comentarios.js` y el backend). Cada entrega nueva va en el índice `/para-comprender/`, en `/acerca/` y en `/llms.txt`, todo en el mismo commit.

| # | Entrega | Publicada |
|---|---|---|
| 1 | Para entrar al Sanedrín había que saber de hechicería (Sanedrín 17a, 65b, 67b, 68a · Shabat 75a) | 2026-12-31 |
| 2 | Tu carácter según el día en que naciste (Shabat 156a) | martes 5-ene-2027 (pendiente) |
