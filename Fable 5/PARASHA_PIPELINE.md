# PARASHA_PIPELINE.md — Motor semanal de la parashá
### El proceso semiautónomo que alimenta sitio, membresía, newsletter y canal

## Cadencia
Cada semana, idealmente **lunes o martes** (la parashá se lee el Shabat
siguiente). Duración total del humano: **~45 min/semana**. Del agente: 1 sesión.

## División del trabajo

### Lo que hace el AGENTE (1 sesión semanal)
1. Consultar la parashá de la semana (Hebcal API, geonameid 3995465) y la
   posición del Gran Ciclo (API propia `/api/calendar/today`).
2. Redactar el paquete de 4 piezas con fuentes citadas (plantilla: carpeta
   `parasha/devarim-5786/` como referencia de estructura y voz):
   - **Página pública** → **primero archivar** la entrega saliente: copiar
     `plataforma/parasha/index.html` a `plataforma/parasha/<parasha>-5786/index.html`
     y ajustar canonical, `og:url`, `@id`/`url`/`mainEntityOfPage` del JSON-LD,
     la banda `.archivo-aviso` y el enlace «Parashá actual» en nav y footer.
     *Después* reescribir `parasha/index.html` con la parashá nueva (título,
     fechas, lectura, comentario ~70%, CTA membresía, `<title>`, metas OG y
     línea de fuentes). Añadir la URL archivada al `sitemap.xml` y la ficha
     nueva a `parasha/archivo/index.html`. Cada entrega conserva su URL
     permanente: `/parasha/` es siempre «la semana actual».
   - **Guía de miembros** (`GUIA_MIEMBROS_<parasha>_<año>.md`): comentario
     íntegro + 5 preguntas de estudio + práctica de la semana + fuentes.
   - **Guion de video** (`GUION_VIDEO_...md`): gancho, 4 bloques, cierre con
     CTA, título A/B, miniatura, descripción y comentario fijado.
   - **Newsletter** (`NEWSLETTER_...md`): asunto + cuerpo corto con enlaces.
2b. **Paquete de datos del «sólo aquí»** (desde Miketz 5787; método en
   `/metodologia/`). `nueva-parasha.sh` crea `datos/<slug>-<año>/` y deja en el
   recuadro el desplegable «Cómo se calculó» con TODO. Hay que poner:
   - `reproducir.py`: Python estándar, **sin la base**, implementa las reglas
     del calendario (copiar el núcleo de `datos/miketz-5787/reproducir.py`) y
     la regla exacta de la cifra; **sale con 1 si una cifra publicada no
     coincide**. Si la entrega cae después de Pésaj, implementar las uniones y
     decir si sigue Israel o la diáspora.
   - los CSV que genera (una fila por año; uno pequeño si hay proyección);
   - cruzar el CSV fila por fila contra `gran_ciclo_hebreo.db` (0 discrepancias)
     y decirlo en el desplegable y en EXPERIMENT_LOG;
   - la fila de la entrega en la tabla `#datos` de `metodologia/index.html`.
3. Añadir la entrega a la lista de `/acerca/#parasha` (la página de
   referencia para buscadores e IA; ver SEO.md).
   Commit + push a `main` (deploy automático) + verificación con curl.
   Después del deploy, en este orden: `./generar-sitemap.sh` (el propio
   commit mueve los `lastmod`) y `./indexnow.sh`. **Search Console es manual**
   y va en el resumen final al humano, siempre: Sitemaps → reenviar
   `sitemap.xml` (1 min) — Google no lo relee solo: el 28-ago-2026 llevaba 41
   días sin releerse y había descubierto 4 de 11 URLs. La automatización por
   API (`./search-console.sh`) se intentó el 20-dic-2026 y quedó INACTIVA:
   Search Console rechaza la cuenta de servicio («correo no encontrado») por
   las dos vías (Añadir usuario y Agregar propietario). No reintentar sin que
   el humano lo pida. La «solicitud de indexación» por URL no tiene API
   legítima.
4. Registrar la entrega en EXPERIMENT_LOG.md.
6. **Paquete de Facebook** (piloto de 4 semanas desde Vayeji 5787; diagnóstico
   en EXPERIMENT_LOG, 20-dic-2026): `Fable 5/parasha/<slug>-<año>/facebook/` con
   `FACEBOOK_<slug>_<año>.md` (pregunta, versículo, dato, Reel y publicación
   larga; el enlace SIEMPRE en el primer comentario, nunca en el cuerpo) y las
   tarjetas 1080×1350 de `generar_tarjetas.py` (Chrome headless; revisar cada PNG
   antes de entregarlo). Mismo rigor: toda cita verificada y todo dato cruzado
   contra la base de datos.
   **Agente de Meta (Muse), desde Vayeji 5787:** el humano le entrega el paquete
   para que lo distribuya y modere. Al final de este paso correr
   `python "Fable 5/meta-agente/generar_para_agente.py" "Fable 5/parasha/<slug>-<año>/facebook"`,
   que escribe `PARA_EL_AGENTE_META.txt` (una ficha por publicación, texto plano;
   sale con 1 si falta una hora o una imagen, o si un texto o primer comentario pasa de 1.024 caracteres: la herramienta del agente no admite más, y el agente no recorta. Escribir cada publicación dentro de ese límite; una versión extendida puede ir aparte, en un bloque de código, para que la publique el humano a mano). Las reglas fijas del agente están
   en `Fable 5/meta-agente/INSTRUCCIONES_PERMANENTES.md`: si cambia un precio,
   un enlace o una regla, actualizarlas y avisar al humano de que las vuelva a
   pegar. Cada lunes el agente le da al humano un informe; pedírselo y usarlo
   para ajustar el paquete siguiente.
5. **Comentarios:** leer `respaldos/vps/revision-comentarios.json` del repo Zivug (lo
   trae cada día la tarea de Windows «Zivug - traer respaldos del VPS»).
   Informar al humano de los **retenidos** por el filtro automático (motivo
   probable y si parecen legítimos, para liberarlos con `/admin/<id>/mostrar`)
   y de cualquier comentario visible que no debería estarlo. Si el archivo
   tiene más de 2 días (`generado`), la tarea o el cron no están corriendo:
   decirlo.

### Lo que hace el HUMANO (~45 min — checkpoint editorial OBLIGATORIO)
1. **Revisar la doctrina y las fuentes** de la página pública y la guía
   (10–15 min). Regla de la casa: ninguna cita inventada; ante la duda,
   generalizar la referencia o quitarla.
2. **Producir el video** con el guion (o grabar solo la voz). Si usa voz/
   imágenes sintéticas: marcar "contenido alterado o sintético" al subir.
3. **Publicar el video** jueves o viernes AM + pegar descripción y comentario
   fijado del guion.
4. **Enviar la newsletter.** Desde Vayeji 5787: el agente deja
   `BOLETIN_para_pegar.txt` (texto plano) en la carpeta de la parashá; el humano
   se lo pasa a **Grok**, que tiene acceso al Gmail de la escuela, con
   `Fable 5/grok/INSTRUCCIONES_BOLETIN.md`. Grok arma la lista desde los
   correos de FormSubmit y deja un BORRADOR con los suscriptores en CCO; el
   humano lo revisa y lo envía. (El conector de Gmail de Claude no mantiene la
   sesión, dic-2026.) Migrar a Brevo cuando la lista pase de ~50 correos.
5. **Enviar la guía a los miembros** (correo a la lista de suscriptores de
   Stripe: Dashboard → Clientes → filtrar suscripción activa).

## Comentarios públicos (desde Vayeshev 5787)
Cada página de parashá termina con la sección de comentarios (`/assets/comentarios.js`,
backend `api.zoharlatinoamerica.site/comentarios/<slug>`). `nueva-parasha.sh` la clona
sola: el slug se toma de la URL. Parte del checkpoint semanal del humano: revisar los
comentarios nuevos (comando de moderación en el CLAUDE.md del repo padre) y, si hay
preguntas buenas, responderlas en la entrega siguiente o en la guía.

## Reglas editoriales fijas
- Toda afirmación con fuente: Tanaj (libro cap:vers), Rashi/Sifrei/Midrash,
  Zohar (sección; folio solo si está verificado), Talmud (tratado y folio).
- La reprensión/corrección siempre en la voz de la casa: sin polémica, sin
  política partidista, sin promesas materiales.
- El contenido público es ~70% del valor; la guía de miembros agrega
  preguntas, práctica y la capa del Gran Ciclo desarrollada.
- Declarar contenido sintético en YouTube cuando aplique (política de
  contenido inauténtico, jul-2025).

## Calendario de las entregas (5786)
| Shabat | Parashá | Nota |
|---|---|---|
| 18 jul 2026 | **Devarim** ✅ | Shabat Jazón — archivada en `/parasha/devarim-5786/` con video |
| 25 jul 2026 | **Vaetjanán** ✅ | Shabat Najamú — archivada en `/parasha/vaetchanan-5786/` con video |
| 1 ago 2026 | **Ékev** ✅ | 18 de Av — archivada en `/parasha/ekev-5786/`; video pendiente del humano |
| 8 ago 2026 | **Reé** ✅ | 25 de Av — entregada el 12 ago (4 días tarde) en `/parasha/ree-5786/`; video pendiente |
| 15 ago 2026 | **Shoftim** ✅ | 2 de Elul — entregada el 12 ago en `/parasha/shoftim-5786/`; arranca la serie de teshuvá; video pendiente |
| 22 ago 2026 | **Ki Teitzei** ✅ | 9 de Elul — entregada el 20 ago (2 días antes) en `/parasha/ki-teitzei-5786/`; video pendiente |
| 29 ago 2026 | **Ki Tavó** ✅ | 16 de Elul — entregada el 28 ago (víspera del Shabat) en `/parasha/ki-tavo-5786/`; Devarim 26:1–29:8 · Haftará Yeshayahu 60:1–22 (sexta de consuelo); video pendiente |
| 5 sep 2026 | **Nitzavim-Vayeilej** ✅ | 23 de Elul — entregada el 2 sep (3 días antes) en `/parasha/nitzavim-vayelech-5786/`; Devarim 29:9–31:30 · Haftará Yeshayahu 61:10–63:9 (séptima de consuelo); **última entrega del ciclo 5786**; video pendiente |
| 12 sep 2026 | **Rosh Hashaná 5787** | 1 de Tishrei — **cae en Shabat**: por eso Nitzavim y Vayeilej se leen juntas (SA OJ 428:4) y el primer día no se toca el shofar (SA OJ 588:5). Empieza el ciclo 5787: posición 11/19, **año bisiesto** |
| 19 sep 2026 | **Haazinu** ✅ | 8 de Tishrei 5787, **Shabat Shuvá** — entregada el 13 sep (Rosh Hashaná II, 6 días antes) en `/parasha/haazinu-5787/`; Devarim 32:1–52 · Haftará Hoshea 14:2–10 + Yoel 2:15–27 (sefaradí: + Mijá 7:18–20); **primera entrega del ciclo 5787**; año de 385 días que empieza en Shabat (283/6004; anterior AM 5763, siguiente AM 5814); video pendiente |
| 26 sep 2026 | *(Sukot I — sin parashá)* | 15 de Tishrei, Shabat con luna llena. La siguiente parashá ordinaria es **Bereshit**, 10 oct 2026 (Hebcal) |
| 4 oct 2026 (domingo) | **Vezot HaBerajá** ✅ | 23 de Tishrei, **Simjat Torá** (diáspora) — entregada el 26 sep (Sucot I, 8 días antes) en `/parasha/vezot-haberaja-5787/`; Devarim 33:1–34:12 + Bereshit 1:1–2:3 · Haftará Yehoshúa 1:1–18; la única parashá sin Shabat propio (el 23 de Tishrei cae en Shabat 0 veces en 6.004 años); cierra la serie de Devarim; video pendiente |
| 10 oct 2026 | **Bereshit** ✅ | 29 de Tishrei, Shabat Majar Jódesh — entregada el 2 oct (Hoshaná Rabá, 8 días antes) en `/parasha/bereshit-5787/`; Bereshit 1:1–6:8 · Haftará I Shmuel 20:18–42; molad de Jeshván domingo 9:43 + 2 jalakim; Bereshit cae en víspera de Rosh Jódesh sólo en 1.715/6.004 años (los de Rosh Hashaná en Shabat); video pendiente |
| 17 oct 2026 | **Nóaj** ✅ | 6 de Marjeshván — entregada el 14 oct (3 días antes) en `/parasha/noach-5787/`; Bereshit 6:9–11:32 · Haftará Yeshayahu 54:1–55:5 (sefaradí 54:1–10); la salida del Shabat abre la noche del 7 de Marjeshván, inicio de la petición de lluvia en Israel (sólo cuando Nóaj cae el 6: 1.715/6.004 años, los de Rosh Hashaná en Shabat); video pendiente |
| 24 oct 2026 | **Lej Lejá** ✅ | 13 de Marjeshván — entregada el 24 oct (**el mismo Shabat de la lectura**) en `/parasha/lech-lecha-5787/`; Bereshit 12:1–17:27 · Haftará Yeshayahu 40:27–41:16 (igual en ambos ritos); «sal de tu astrología» y el nombre que cambia el mazal; del pacto entre las piezas al Éxodo, 22.435 semanas exactas en el calendario fijo; video pendiente |
| 31 oct 2026 | **Vayerá** ✅ | 20 de Marjeshván — entregada el 30 oct (víspera) en `/parasha/vayera-5787/`; Bereshit 18:1–22:24 · Haftará Melajim II 4:1–37 (sefaradíes 4:1–23); «la hora señalada»; sólo aquí: el 2 de Tishrei nunca cae en Shabat (0/6.004) |
| 7 nov 2026 | **Jayé Sará** ✅ | 27 de Marjeshván, Shabat Mevarjim Kislev — entregada el 6 nov (víspera) en `/parasha/chayei-sara-5787/`; Bereshit 23:1–25:18 · Haftará Melajim I 1:1–31 (igual en ambos ritos); «entrar en los días»; sólo aquí: Jayé Sará bendice Kislev en 4.089/6.004 años (en los 1.915 con RH en jueves cae el 22 y la bendición pasa a Toldot) |
| 14 nov 2026 | **Toldot** ✅ | 4 de Kislev — entregada el 13 nov (víspera) en `/parasha/toldot-5787/`; Bereshit 25:19–28:9 · Haftará Malají 1:1–2:7 (igual en ambos ritos); «la voz y las manos»; sólo aquí: el 1 de Kislev nunca cae en Shabat (0/6.004), Toldot lee a Malají en 4.089/6.004 años (en los 1.915 con RH en jueves cae el 29 de Marjeshván y se lee *Majar Jódesh*); de la bendición a la muerte de Yitzjak, 57 años = 3 ciclos = 705 lunas |
| 21 nov 2026 | **Vayetzé** ✅ | 11 de Kislev — entregada el 20 nov (víspera) en `/parasha/vayetze-5787/`; Bereshit 28:10–32:3 · Haftará Hoshea 12:13–14:10 (ashkenazí) / 11:7–12:12 (sefaradí); «la piedra y la escalera»; sólo aquí: Vayetzé nunca cae el 8 de Kislev (sombra del 1 de Kislev); los 20 años con Laván (AM 2185→2205) cubren el ciclo #116 entero, 7.324 días, 248 lunas (como la espera de Toldot); los 7 años por Rajel = 2.569 días = 367 semanas exactas |
| 28 nov 2026 | **Vayishlaj** ✅ | 18 de Kislev — entregada el 27 nov (víspera) en `/parasha/vayishlach-5787/`; Bereshit 32:4–36:43 · Haftará Ovadia 1:1–21 (igual en ambos ritos, Hebcal diáspora e Israel); «el sol que salió para él»; sólo aquí: Vayishlaj nunca cae el 15 de Kislev, y por la misma sombra el 25 de Kislev nunca cae en martes (0/6.004); Janucá empieza en Shabat en 1.108/6.004 años (RH en Shabat + Jeshván de 30 días), este año y el próximo |
| 5 dic 2026 | **Vayeshev** ✅ | 25 de Kislev, **Janucá I en Shabat**, Shabat Mevarjim Tevet — entregada el 3 dic (2 días antes) en `/parasha/vayeshev-5787/`; Bereshit 37:1–40:23 + Bamidbar 7:1–17 · Haftará Zejariá 2:14–4:7; «la chispa y el pozo»; sólo aquí: Vayeshev cae en Janucá exactamente en los 1.715 años con RH en Shabat (mismo conjunto, año por año); dos Shabatot de Janucá en 1.108/6.004, la vez anterior hace 17 años (5770); los 17+17 años de Yaakov con el calendario fijo: 6.232 vs 6.202 días (un mes intercalado) |
| 12 dic 2026 | **Miketz** ✅ | 2 de Tevet, **Janucá VIII en Shabat** — entregada el 11 dic (víspera) en `/parasha/miketz-5787/`; Bereshit 41:1–44:17 + Bamidbar 7:54–8:4 · Haftará Melajim I 7:40–50 (Meguilá 31a; SA OJ 684:2); «el fin del olvido»; sólo aquí: Miketz cae en Janucá en 5.397/6.004 años (fuera sólo el 4 de Tevet, 607), nunca el día V; día VIII en 1.108 (5787 y 5788); abundancia y hambre proyectadas = 2.569 días cada una (367 semanas) |
| 19 dic 2026 | **Vayigash** ✅ | 9 de Tevet, víspera del ayuno del 10 de Tevet (domingo 20) — entregada el 16 dic (3 días antes) en `/parasha/vayigash-5787/`; Bereshit 44:18–47:27 · Haftará Yejezkel 37:15–28 (Hebcal); «cuando los reyes se acercan»; sólo aquí: el 10 de Tevet nunca cae en Shabat ni en lunes (0/6.004) y es el único de los cuatro ayunos que cae en viernes (1.206; 3 de Tishrei, 17 de Tamuz y 9 de Av: 0), confirmando a Abudraham (Beit Yosef OJ 550); Vayigash en la víspera del ayuno en 1.801 años; datos en `/datos/vayigash-5787/` |
| 26 dic 2026 | **Vayeji** ✅ | 16 de Tevet, Shabat Jazak — entregada el lunes 21 dic (5 días antes) en `/parasha/vayechi-5787/`; Bereshit 47:28–50:26 · Haftará Melajim I 2:1–12 (Hebcal); «la parashá cerrada»; sólo aquí: Vayeji nunca cae el 15 ni el 17 de Tevet (exigirían el 10 de Tevet en lunes o en Shabat), el 16 es la fecha más frecuente (1.801/6.004), 599 años al día siguiente del ayuno en viernes; datos en `/datos/vayechi-5787/`; primera semana del agente de Meta |
| 2 ene 2027 | **Shemot** ✅ | 23 de Tevet, Shabat Mevarjim Shevat, primer Shabat de Shovavim-Tat — entregada el lunes 28 dic (5 días antes) en `/parasha/shemot-5787/`; Shemot 1:1–6:1 · Haftará Yeshayahu 27:6–28:13; 29:22–23 (sefaradí: Yirmiyahu 1:1–2:3) (Hebcal); «llamados por su nombre»; sólo aquí: Shemot nunca cae el 22 ni el 24 de Tevet (el 1 de Shevat = 10 de Tevet + 20 días nunca cae en domingo ni en viernes), bendice Shevat en 2.408/6.004 años, Vaerá en Rosh Jódesh en 1.801 (los mismos con Shemot el 23); molad de Shevat jueves 23:55 + 5 p; datos en `/datos/shemot-5787/` |
| 9 ene 2027 | **Vaerá** | 1 de Shevat, **Shabat Rosh Jódesh** — Shemot 6:2–9:35 + Bamidbar 28:9–15 · Haftará Yeshayahu 66:1–24 (Hebcal; la de Shabat Rosh Jódesh). **Siguiente entrega.** Slug `vaera-5787`; Vaerá cae 91 días después de Bereshit (la primera unión posible sigue siendo Vayakhel-Pekudei). Pedirla el lunes 4 ene |

> **Lección de Nitzavim-Vayeilej (2 sep 2026):** `nueva-parasha.sh` usa `perl
> -0pi`, que **no falla cuando la regex no casa**. Con ficheros en CRLF, las
> anclas `\n` convertían pasos enteros en no-ops silenciosos — la página nueva
> salió una vez con el texto completo de la semana anterior y el script dijo
> «hecho». Ya está corregido (normalización a LF + anclas `\r?\n` + bloque de
> verificación 4b que sale con error). Regla general: **el gate `grep -n TODO`
> sólo prueba que se rellenaron los huecos que el script logró abrir, no que
> el script haya hecho su trabajo.** Antes de commitear, leer siempre el
> `git diff` de los ficheros que el script dice haber tocado.

> **Lección de Reé (atrasada):** publicar **antes** del Shabat de la lectura.
> Si una entrega se atrasa, publicarla igual en cuanto se pueda — `datePublished`
> lleva la fecha real de publicación, la meta-linea lleva la fecha de la lectura,
> y el permalink del archivo no pierde la posición.

## Métricas que importan (revisar en Fase 5)
- Visitas a /parasha/ (Vercel Analytics)
- Clics al Payment Link de membresía (Stripe → Payment Links → métricas)
- Nuevos miembros activos (Stripe → Suscripciones)
- Suscripciones al boletín (correos de FormSubmit)
- Retención del video semanal (YouTube Studio)
