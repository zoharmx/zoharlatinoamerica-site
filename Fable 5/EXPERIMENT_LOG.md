

## FASE 1 — CONSTRUCCIÓN (2026-07-15, en curso)

### Datos reales recibidos del operador

**YouTube (@zoharlatinoamerica, NO monetizado aún):**
- 1,731 suscriptores (+274 en 28 días) — **ya supera el umbral de 1,000 del YPP**
- 14.7K vistas y **2,457 horas de reproducción en solo 28 días** (umbral YPP:
  4,000 h en 12 meses → al ritmo actual de ~88 h/día lo cruza en ~2-3 semanas
  si no lo cruzó ya)
- El motor es UN video: "El Secreto del Sagrado Libro del Zohar (LA PELÍCULA)"
  (2h14m): 14,190 vistas/28d, 118K impresiones, 7.9% CTR, ~959 vistas/48h — 
  YouTube lo está distribuyendo activamente AHORA
- Video nuevo "SEFARAD" (1-jul): retención excelente (45.2% en 15 min) pero
  solo 598 impresiones — necesita empuje desde la película
- Facebook: 3,407 seguidores, actividad baja (35 visitas/28d) — canal secundario

**Análisis honesto:** AdSense a esta escala dará ~$30–90 USD/mes (RPM
espiritualidad ES es bajo). El ingreso real vendrá de donaciones + membresía +
productos. Pero activar YPP es gratis y suma — hay que solicitarlo apenas cruce
las 4,000 h.

### Qué se construyó (portal, rama `fase-1-monetizacion`, commit c77c3b7)
1. **Sección "El tiempo sagrado, hoy"**: día hebreo actual EN VIVO desde la
   API propia del Gran Ciclo (verificada: CORS abierto) + parashá de la semana
   vía Hebcal con velas/havdalá de Monterrey (verificada: Parashat Devarim).
   Diferenciador único: nadie más muestra el ciclo de intercalación #305.
2. **Sección "Sostén este estudio"**: tzedaká de monto libre + membresía
   mensual de la escuela ($5 USD/mes propuesto), vía Stripe Payment Links.
   Config `PAGOS` en JS: sin links todo queda oculto → deploy seguro.
3. **Verificación en navegador local** (localhost:4173): ambos paneles
   renderizan con datos reales, cero errores de consola, sección de pagos
   correctamente oculta sin configurar.

### Qué falló y cómo se corrigió
- Commit vía PowerShell 5.1 rompió por comillas anidadas en `-m` → se usó
  Bash con `git commit -F` y archivo de mensaje.
- La extensión del navegador no permite `file://` → servidor local `npx serve`.

### Estado
🔨 En curso. ~~Bloqueado por checkpoint de Stripe~~ → resuelto, ver Fase 2.

---

## FASE 2 — INFRAESTRUCTURA DE COBRO (2026-07-15) ✅ COMPLETA

### Qué se hizo
El operador entregó su clave secreta de Stripe **en modo live** por chat.
Con ella se creó vía API (curl → api.stripe.com):
- Precio `price_1TtSQgGXeYkobMUF9W6x248j` — Tzedaká, monto libre USD
  (mín $2, sugerido $18) + Payment Link `https://buy.stripe.com/6oU4gzcu6fCI5Nnash2cg00`
- Precio `price_1TtSQhGXeYkobMUFAoVWqyzb` — Membresía $5 USD/mes recurrente
  + Payment Link `https://buy.stripe.com/cNi14nalYbms2Bb9od2cg01`
- Ambos links verificados con HTTP 200 y conectados al portal
  (commit `57e8951` en rama `fase-1-monetizacion`).

### Nota de seguridad (registrada por honestidad del experimento)
La clave compartida es la **secreta live de cuenta completa** y viajó por
chat. Recomendación entregada al operador: rotarla en el dashboard
(Developers → API keys → Roll) cuando terminemos la configuración — los
Payment Links y precios ya creados NO dependen de la clave y seguirán
funcionando. A futuro: claves restringidas por permiso. La clave NO se
guardó en ningún archivo ni repositorio.

### Estado
✅ El sistema puede cobrar. Falta el deploy (Fase 3) — decisión del operador
pendiente sobre qué tarjetas publicar (ver D-005: modelo de financiamiento).

---

## FASE 3 — DESPLIEGUE (2026-07-15) ✅ COMPLETA

### Qué se hizo
1. El operador aprobó la opción (a): desplegar todo.
2. Merge `fase-1-monetizacion` → `main` (commit `865debf`) + push a GitHub →
   deploy automático de Vercel. Verificado en vivo en <1 minuto.
3. **Verificación de producción en navegador real** (zoharlatinoamerica.site):
   - Sección "El cielo hebreo en este instante": 1 Av 5786 AM · Rosh Chodesh ·
     Ciclo #305 año 10/19 (datos vivos de la DB propia) + Parashat Devarim ·
     פרשת דברים · velas/havdalá Monterrey. ✅
   - Sección "Sostén este estudio": ambas tarjetas renderizan; "SOSTÉN"
     activo en la navegación. ✅
   - **Flujo de compra punta a punta**: checkout live de Stripe abre
     correctamente — "Tzedaká · Sostén de Zohar Latinoamérica, USD 18.00,
     importe modificable", formulario de tarjeta y botón Pagar operativos.
     (No se ejecutó pago real; verificación visual del checkout.) ✅

### Evidencia
- Sitio: https://zoharlatinoamerica.site (secciones #tiempo y #sosten)
- Checkout tzedaká: https://buy.stripe.com/6oU4gzcu6fCI5Nnash2cg00
- Checkout membresía: https://buy.stripe.com/cNi14nalYbms2Bb9od2cg01
- Commits: c77c3b7, 57e8951, merge 865debf (repo zoharmx/zoharlatinoamerica-site)

### Estado
✅ EN PRODUCCIÓN. El sistema existe, funciona y puede cobrar. Siguiente:
FASE 4 (motor de distribución).

---

## FASE 4 — MOTOR DE DISTRIBUCIÓN (2026-07-15, primera entrega ✅)

### Decisión previa registrada (D-006)
La API del Gran Ciclo NO se monetiza como negocio B2B por ahora (mercado con
precio $0 — Hebcal es gratuito y CC-BY; la unicidad real está en la capa
interpretativa, que solo vale para la audiencia B2C propia). La DB queda como
foso competitivo de los productos propios.

### Primera entrega del pipeline semanal: PARASHAT DEVARIM 5786
(Shabat Jazón, 18-jul-2026). Paquete completo de 4 piezas:
1. **Página pública** https://zoharlatinoamerica.site/parasha/ — comentario
   con fuentes (Rashi/Sifrei, Zohar-Raaiá Mehemná, Yeshayahu, Berditchever) +
   capa exclusiva del Gran Ciclo (año 10/19 ciclo #305) + CTA membresía.
   DESPLEGADA y verificada (HTTP 200, commit 0cfd08a). El widget del portal
   ahora enlaza aquí. Sitemap actualizado.
2. **Guía de miembros** (producto de la membresía $5/mes): comentario íntegro
   + 5 preguntas de jevruta + práctica de la semana. Local:
   `parasha/devarim-5786/GUIA_MIEMBROS_devarim_5786.md` (no se publica en el
   repo público).
3. **Guion de video** 12–14 min con gancho, 4 bloques, títulos A/B, miniatura,
   descripción y comentario fijado listos para pegar.
4. **Newsletter** con asunto y cuerpo listos para enviar jueves/viernes.

### Infraestructura del motor
`PARASHA_PIPELINE.md`: runbook semanal completo — división agente/humano
(~45 min humanos/semana: revisión doctrinal, producción del video, envíos),
reglas editoriales fijas (fuentes obligatorias, declaración de contenido
sintético), calendario de próximas 5 entregas y métricas a vigilar.

### Estado
✅ Motor operando con su primera entrega. Pendiente del humano esta semana:
producir/publicar el video de Devarim, enviar newsletter, actualizar la
descripción de la película. Siguiente fase del agente: FASE 5 (dashboard de
métricas + OPERATIONS.md + VERIFICATION.md).

---

## FASE 4 — ENTREGA 3: PARASHAT ÉKEV 5786 (2026-07-28)

### Estado de la indexación en Google (verificado hoy, `site:` público)
Cambio real desde el diagnóstico del 17 de julio, cuando el sitio estaba en
cero. Hoy Google devuelve **3 URLs indexadas**:

| URL | Estado |
|---|---|
| `/` | ✅ Indexada — y **posición #1 para «Zohar Latinoamérica»** |
| `/biblioteca/` | ✅ Indexada (fue la primera, 19 jul) |
| `/parasha/archivo/` | ✅ Indexada (creada el 20 jul) |
| `/ensayo/` | ❌ Todavía no |
| `/parasha/` | ❌ Todavía no |
| `/parasha/devarim-5786/` | ❌ Todavía no |

Lectura: la hipótesis de SEO.md se confirmó — el techo no era técnico. Las
dos URLs que entraron después de la biblioteca son las dos que tienen texto
propio y estable. `/parasha/` es sospechosa de no entrar precisamente porque
se sobreescribe cada semana; el archivo por URL permanente (introducido en
`65ac2fc`) es la corrección estructural, y el archivo ya está dentro.

No se pudo entrar a Search Console: el navegador está en `hoymismofletes@` y
la propiedad es de `zoharlatinoamerica@`. Queda como tarea manual del humano.

### Video de Vaetchanan incorporado (`7b5770b`)
`vTCG2vD8CFM` — «Libro del Zohar - Parashá VAETCHANAN y el Shemá», publicado
el Shabat 25 jul. Mismo patrón que Devarim: iframe *nocookie*, `VideoObject`
en `@graph` enlazado al `Article`, og:image al thumbnail, uploadDate en ISO
8601 con zona de Monterrey.

### Entrega 3 del pipeline semanal: PARASHAT ÉKEV
(Shabat 1-ago-2026 · 18 de Av 5786 · Devarim 7:12–11:25 · Haftará Yeshayahu
49:14–51:3 — verificado vía Hebcal.) Paquete completo:
1. **Página pública** `/parasha/` reescrita para Ékev. Vaetchanan archivado en
   `/parasha/vaetchanan-5786/` **con su video**, siguiendo el patrón de
   Devarim. Archivo y sitemap actualizados (7 URLs).
2. **Guía de miembros**, 3. **Guion de video**, 4. **Newsletter** en
   `parasha/ekev-5786/` (no se publican en el repo público).

**Eje de la entrega**: Rashi lee *ékev* como «talón» — las mitzvot ligeras que
el hombre pisa sin verlas — y de ahí cuelga la bendición entera. El Zohar
(Ékev 1, Ra'aya Mehemna) llama *ladrón* al que no bendice, porque la bendición
sostiene el canal; Menajot 43b saca cien bendiciones diarias de *mah*→*me'á*;
Berajot 33b advierte lo inverso (no creer pequeño lo que a Moshé le resultaba
fácil); y la haftará responde a «me olvidaste» con el censo de estrellas de
Berajot 32b. Cierre en cruz: el talón abajo, las estrellas arriba, un solo
principio. Hilo con las dos semanas anteriores: defecto→revelación (Devarim),
negación→abundancia (Vaetchanan), insignificancia→fundamento (Ékev).

**Verificación de fuentes**: todas las citas se contrastaron contra Sefaria
(API) antes de escribir — Rashi 7:12 y 10:12, Devarim 8:3/8:10/10:12, Zohar
Ékev 1, Menajot 43b:15, Berajot 33b:23–25, Berajot 32b:15–17, Taanit 26b:4,
Yeshayahu 49:14–15, Pesikta de-Rav Kahana 17. Cero citas de memoria.

### Pendiente del humano esta semana
1. Revisar doctrina y fuentes de `/parasha/` (checkpoint editorial).
2. Correr `./indexnow.sh` tras el deploy.
3. En Search Console (cuenta `zoharlatinoamerica@`): solicitar indexación de
   `/parasha/vaetchanan-5786/` y **re-solicitar** `/ensayo/`, `/parasha/` y
   `/parasha/devarim-5786/`, que siguen fuera.
4. Producir y publicar el video de Ékev (jue 30 / vie 31), enviar newsletter y
   la guía a los miembros.

---

## FASE 4 — ENTREGA 4: PARASHAT REÉ 5786 (2026-08-12, entregada 4 días tarde)

La cadencia semanal se rompió una vez: Reé (Shabat 8 ago) se entregó el 12 de
agosto, dentro de la semana de Shoftim. Se publicó igual — archivando Ékev —
y al día siguiente se publicó Shoftim a tiempo para su Shabat (15 ago).

**Página pública** `/parasha/ree-5786/` — «la elección que se pone delante de
los ojos». Eje de la entrega: la apertura con un imperativo de vista en
singular («Reé»), Rashi 11:26 (cada uno ve por sí mismo), la elección como
valle entre Gerizim y Ebal (11:29; Zohar, Reé 3:95a), el pecado de
*lehit'alem* — hacerse el que no vio — en la ley de la cosa perdida
(22:1–3), «Jerusalén fue destruida porque no fueron más allá de la línea de
la ley» (Bava Metzia 30b), el diezmo que se puede comprobar (Taanit 9a con
Malaji 3:10), y el arco del ver (Reé) al ser visto (*yera'é*, 16:16).
Haftará (tercera de consuelo): la ciudad de zafiros (Is 54:11–13) y «no leas
*banayich* sino *bonayich*» (Berajot 64a).

**Verificación de fuentes**: Rashi 11:26, 16:19 y 20:8 confirmados contra
Sefaria; Taanit 9a, Sotá 44a y el Tanaj confirmados por la API; el Zohar se
cita a nivel general, sin transcripción inventada. Cero citas de memoria.

## FASE 4 — ENTREGA 5: PARASHAT SHOFTIM 5786 (2026-08-12)

**Página pública** `/parasha/shoftim-5786/` — «la justicia que se aprende a
perseguir». Primera lectura dentro de Elul (2 de Elul). Eje: los jueces
«para ti» en las puertas de la ciudad y del cuerpo (16:18; Zohar, Shoftim
3:95b), *tzedek tzedek tirdof* y el «bet din yafé» de Rashi (16:20;
Sanhedrín 32b), el soborno *she-hu yad* que ciega aun a los sabios (16:19),
el rey que escribe su copia de la Torá (17:16–19; Sanhedrín 21b), el «ni a
derecha ni a izquierda» del Sifrei 154 (17:11), los letreros «refugio» de
Makot 10b (19:3) y el temeroso por sus faltas de Sotá 44a (20:8). Haftará
(cuarta de consuelo): «Yo, yo soy vuestro consolador» — *anojí anojí* contra
*tzedek tzedek* (Is 51:12; 52:1; 52:7).

**Gran Ciclo** (verificado vía API el 12 ago): año 5786, posición 10/19,
ciclo #305; luna menguante en 29 Av; Rosh Jodesh Elul = luna nueva el 14 ago;
en Elul la luna completa un ciclo entero — la imagen de la teshuvá.

**Paquete editorial completo** (guía de miembros + guion de video +
newsletter) en `Fable 5/parasha/ree-5786/` y `Fable 5/parasha/shoftim-5786/`.
Redirect de `/parasha/` → `/parasha/shoftim-5786/`; sitemap regenerado (9
URLs); cero TODOs pendientes; `generar-sitemap.sh --check` en verde.

### Pendiente del humano esta semana
1. Revisar doctrina y fuentes de Reé y Shoftim (checkpoint editorial).
2. Producir y publicar los videos de Reé y Shoftim (guiones listos).
3. Enviar la newsletter y la guía a los miembros.
4. Tras el deploy: `./indexnow.sh`; y en Search Console, solicitar
   indexación de `/parasha/ree-5786/` y `/parasha/shoftim-5786/`.

## FASE 4 — ENTREGA 6: PARASHAT KI TEITZEI 5786 (2026-08-20)

Entregada el jueves 20 de agosto, **dos días antes** del Shabat del 22 (9 de
Elul). Se recupera la regla de publicar antes de la lectura; la cadencia
había quedado en pausa desde el 12 de agosto por indisponibilidad del humano.

**Página pública** `/parasha/ki-teitzei-5786/` — «la guerra que se gana por
los que se quedan atrás». Tesis de la entrega: las 74 mitzvot de Ki Teitzei
(la mayor concentración de la Torá, cuenta del Séfer HaJinuj) no son un cajón
de sastre sino un solo mapa — el plural/singular de 21:10 («tus enemigos» /
«lo entregue»), leído con el Zohar como la salida del alma al cuerpo, define
el campo de batalla como el trato con el que está en desventaja. Recorrido:
la cautiva y *lo dibrá Torá elá kenégued yétzer hará* (Rashi 21:11;
Kidushín 21b) con el encadenamiento cautiva → esposa aborrecida → hijo
rebelde; *lo tujal lehitalem*, «no **puedes** desentenderte» (22:3) y *hakem
takim imó* (22:4); el nido (22:6–7) con la prohibición de explicarlo
(Berajot 5:3) y la discusión abierta de Julín 142a; el pretil y *hanofel*
con artículo (22:8); el molino en prenda (24:6), el jornal antes del ocaso
(24:15) y la gavilla olvidada (24:19); y el cierre: las pesas íntegras
(25:13–15) pegadas a Amalek (25:17–18), con Rashi 25:17 sobre la
yuxtaposición (Tanjumá) y Rashi 25:18 sobre *asher karjá* como enfriamiento
— «Amalek no vence: entibia». Haftará (quinta de consuelo): «canta,
estéril» antes de que nazca nadie, «ensancha el lugar de tu tienda» y «mi
bondad no se apartará de ti» (Is 54:1, 54:2, 54:7, 54:10).

**Gran Ciclo** (verificado vía Hebcal el 20 ago): 9 de Elul 5786; año en
posición **10/19** del ciclo **#305**; la posición 10 **no** es embolismal
— 5786 es año regular de 12 meses, sin Adar II, así que Elul corre directo
al juicio. Rosh Hashaná 5787 = **12 de septiembre de 2026**: faltan 21 días.
Luna a un tercio de la crecida (Rosh Jodesh fue el 14 ago), plenilunio en
seis días.

**Paquete editorial completo** (guía de miembros + guion de video +
newsletter) en `Fable 5/parasha/ki-teitzei-5786/`. Se añaden además al
repositorio los paquetes de Devarim y Ékev, que estaban sin versionar.
Redirect de `/parasha/` → `/parasha/ki-teitzei-5786/`; Shoftim archivada;
sitemap regenerado (10 URLs); cero TODOs; `generar-sitemap.sh --check` en
verde.

**Auditoría de indexación (20 ago, medida sobre Google en vivo).** Ocho días
después de publicar Reé y Shoftim, Google sigue con **3 URLs indexadas** —
`/`, `/biblioteca/` y `/parasha/archivo/` — las mismas del 12 de agosto.
Ningún permalink de parashá ha entrado. La causa es identificable: el paso
manual de «Solicitar indexación» en Search Console no se ejecutó. Bing/DDG
sí trae más superficie (home, biblioteca, ensayo, archivo, devarim, ékev),
que es lo que rinde IndexNow. **Hallazgo positivo**: el sitio es hoy el
**resultado #1 de Google para «Zohar Latinoamérica»** — el objetivo de marca
declarado en `SEO.md` está cumplido.

### Pendiente del humano esta semana
1. Checkpoint editorial de Ki Teitzei (doctrina y fuentes).
2. `git push origin main` para desplegar, y después `./indexnow.sh`.
3. **Search Console (cuenta `zoharlatinoamerica@`) — el cuello de botella
   real**: solicitar indexación de `/parasha/ki-teitzei-5786/` y de los cinco
   permalinks anteriores + `/ensayo/`. Sin este paso el contenido semanal no
   entra a Google.
4. Producir y publicar el video de Ki Teitzei (guion listo); siguen sin video
   Ékev, Reé y Shoftim.
5. Enviar la newsletter y la guía a los miembros.

---

## FASE 4 — ENTREGA 7: PARASHAT KI TAVÓ 5786 (2026-08-28)

### Entrega
Séptima entrega del pipeline semanal, y **la primera publicada en la
víspera misma del Shabat de la lectura** (viernes 28 para el Shabat 29) —
dentro de plazo, aunque más ajustado que Ki Teitzei, que salió con dos días
de margen.

**Fecha y lectura** (Hebcal, geonameid 3995465): 16 de Elul 5786 = **sábado
29 de agosto de 2026**, Parashat Ki Tavó, Devarim 26:1–29:8, Haftará
Yeshayahu 60:1–22 (sexta de consuelo). Velas en Monterrey 18:46 del
viernes 28; havdalá 19:38 del sábado 29.

**Título:** «Ki Tavó: lo que faltó no fue obediencia, fue alegría».

**Tesis.** La parashá abre con el canasto de primicias —cuya mitzvá no es
entregar sino **recitar** (Devarim 26:5–10)— y desemboca en la *tojejá*.
El propio texto declara la causa dos veces, y no coinciden: 28:45 dice
«porque no escuchaste», pero **28:47** dice «por cuanto no serviste al
Eterno tu Dios con alegría y con bondad de corazón, *meróv kol*». No acusa
al rebelde: acusa al que cumplió sin alegría teniéndolo todo. El arco cierra
en 29:3–4 — cuarenta años de ropa que no se gastó y «no os dio… ojos para
ver»: la abundancia tan constante que deja de percibirse. De ahí que el
canasto sea el remedio exacto del capítulo 28.

### Hallazgo de fuentes (el bueno de esta semana)
Sefaria **no tiene sección «Zohar, Ki Tavó»** — el índice salta de Ki Teitzei
a Vayeilej. Citarla habría sido inventar. En su lugar, la API de *links* de
Devarim 28:47 devolvió dos pasajes zoháricos reales que comentan el versículo,
y uno es exactamente lo que la entrega necesitaba (**Zohar, Vayishláj**):

> «¿Qué es *meróv kol*? Aquí, *de tanto tenerlo todo*; y allí, *con falta de
> todo*.»

La misma palabra puesta frente a sí misma — la medida por medida del
castigo en una sola palabra repetida. En el mismo pasaje: desde que se
destruyó el Templo «se apartó la alegría de arriba y de abajo».
**Método confirmado:** cuando la sección zohárica homónima no existe, buscar
el versículo por `api/links` en vez de forzar la referencia.

### Fuentes verificadas contra Sefaria (28 ago, una por una)
Devarim 26:1–11, 26:16–19, 27:1–8, 28:45–48, 28:66–69, 29:1–8 (numeración
hebrea confirmada: 28:69 existe, y 29:1 es «Vayikrá Moshé») · Rashi sobre
26:5 (Laván, de Sifrei Devarim 301), 26:16 («cada día nuevos ante tus ojos»,
Tanjumá Ki Tavó 1), 27:8 («*baer heitev*» = setenta lenguas), 28:47
(«mientras tenías todos los bienes») y 29:3 · Mishná Bikurim 3:2–4 (buey de
cuernos dorados, flauta, artesanos de pie, «hasta el rey Agripas» cargando
el canasto) y 3:8 (oro vs. mimbre de sauce) · Sotá 32a (Guerizim/Ebal y las
setenta lenguas) · Meguilá 31b (Ezrá: las maldiciones de Devarim antes de
Rosh Hashaná, «para que termine el año con sus maldiciones»; Leví bar Butí
tartamudeando ante Rav Huná) · Shabat 30b (la Presencia sólo desde la
alegría de una mitzvá; Elishá y el músico, Melajim II 3:15) · Zohar,
Vayishláj · Yeshayahu 60:1–5 y 60:19–22.
**Descartado por no verificable:** la cuenta tradicional de 98 maldiciones
(Baal HaTurim sobre Devarim 28:15 no está en Sefaria) — se escribió «una
lista que no se termina nunca» en vez de dar un número.

### Gran Ciclo (leído de `gran_ciclo_hebreo.db`, no estimado)
Fila real para 16 Elul 5786: `cycle 305`, `pos_cycle 10`, `quadrant 4`,
`year_type Comun`, `mazal ♍ Betulá`, `moon_phase gibosa menguante`.
El dato que hizo la entrega: **el plenilunio de Elul fue el día 15**, así que
esta lectura cae justo cuando la luna empieza a menguar y sigue menguando
hasta Rosh Hashaná — la única fiesta que cae con la luna oculta. Y la
haftará de esta misma semana dice «ni tu luna menguará» (Yeshayahu 60:20).
La coincidencia es estructural, no anecdótica: Ki Tavó se lee siempre en la
segunda mitad de Elul, luego siempre en luna menguante, y siempre trae
«levántate, resplandece». Rosh Hashaná 5787 = 12 sep 2026: **faltan 14 días**.

### Plataforma
- `/parasha/ki-tavo-5786/` publicada; Ki Teitzei archivada con su banda de
  aviso; redirect 302 de `/parasha/` reapuntado; `ensayo/index.html`
  actualizado; ficha e ItemList en `/parasha/archivo/`; `sitemap.xml`
  regenerado (11 URLs). **Cero TODOs**, JSON-LD válido en las tres páginas
  tocadas y etiquetas HTML balanceadas.
- Paquete editorial completo (guía de miembros + guion de video +
  newsletter) en `Fable 5/parasha/ki-tavo-5786/`.
- **Deuda conocida, no introducida esta semana:** `og:image` y el `image` del
  JSON-LD de todos los permalinks apuntan al thumbnail del video de la
  película (`pfRQjh97G7o`). Es la convención vigente del sitio y se corrige
  por página cuando llega el video propio; no se tocó para no divergir.

### Pendiente del humano esta semana
1. Checkpoint editorial de Ki Tavó (doctrina y fuentes) — hoy, antes de las
   velas (18:46).
2. `git push origin main` para desplegar, y después `./indexnow.sh`.
3. **Search Console (cuenta `zoharlatinoamerica@`) — sigue siendo el cuello
   de botella real**: solicitar indexación de `/parasha/ki-tavo-5786/` y de
   los seis permalinks anteriores + `/ensayo/`. La auditoría del 20 de agosto
   dejó claro que sin este paso el contenido semanal no entra a Google.
4. Producir y publicar el video de Ki Tavó (guion listo); siguen sin video
   Ékev, Reé, Shoftim y Ki Teitzei.
5. Enviar la newsletter y la guía a los miembros.
6. **Preparar el cierre del ciclo**: Nitzavim-Vayeilej (5 sep, 23 de Elul) es
   la última entrega de 5786.

### Search Console, 28 ago — se encontró la causa real del estancamiento

El cuello de botella **no era** «nadie pulsa Solicitar indexación». Era el
sitemap.

**Estado al entrar** (propiedad `sc-domain:zoharlatinoamerica.site`, cuenta
`zoharlatinoamerica@gmail.com`): 3 páginas indexadas, 4 no indexadas, 15 clics.

**El hallazgo.** `sitemap.xml` figuraba **enviado el 17 jul 2026** y **leído
por última vez el 18 jul 2026** — 41 días sin releerse — con **4 páginas
descubiertas**. El sitemap desplegado tenía 11 URLs. Es decir: Ékev, Reé,
Shoftim, Ki Teitzei y Ki Tavó **nunca estuvieron en un sitemap que Google
hubiera leído**. Cada inspección de URL lo confirmaba con la línea «No se ha
detectado ningún sitemap de referencia» y el diagnóstico «Google no reconoce
esta URL». Regenerar el sitemap en cada commit no sirve de nada por sí solo:
Google no vuelve a buscarlo, y `robots.txt` declarándolo tampoco bastó.

**La corrección.** Reenviar `https://zoharlatinoamerica.site/sitemap.xml`
desde Search Console → Sitemaps. Google lo releí **en el acto**: la fila pasó
a «28 ago 2026 / 28 ago 2026 / **11 páginas descubiertas**». El efecto fue
inmediato y verificable en la inspección: Shoftim, Reé, Ékev y Vaetjanán
pasaron de «Google no reconoce esta URL» a **«Descubierta: actualmente sin
indexar»**, ya con `sitemap.xml` como fuente de detección.

**Indexación solicitada (8 URLs, todas confirmadas «Se ha solicitado la
indexación»):** ki-tavo, ki-teitzei, shoftim, reé, ékev, vaetjanán, devarim y
`/ensayo/`. Estado previo de cada una: las cinco recientes «no reconocida» o
«descubierta»; devarim y `/ensayo/` **«Rastreada: actualmente sin indexar»**
(rastreadas el 22 y el 17 de julio y descartadas por Google, que es un
problema distinto — de señal, no de descubrimiento).

**Deuda detectada, no tocada:** sigue registrado un `sitemap.rss` enviado el
30 ene 2025 y leído por última vez el 2 mar 2025. Hoy `https://zoharlatinoamerica.site/sitemap.rss`
**responde 404**. Conviene eliminarlo de Search Console (decisión del humano).

**Nota de acceso, para no repetir la búsqueda:** la propiedad vive en
`zoharlatinoamerica@gmail.com`, que **ya está en la sesión del mismo perfil de
Chrome** como cuenta secundaria — se llega por el conmutador de cuentas
(termina en `/u/1/`), sin cambiar de perfil ni volver a iniciar sesión. Y el
enlace profundo `search-console/inspect?resource_id=...&id=...` **devuelve
404**: hay que abrir la propiedad y usar la barra superior «Inspeccionar las
URL de…».

### Añadir al paso 3 del pipeline
Tras cada publicación, además de `./indexnow.sh`: **reenviar el sitemap en
Search Console**. Es un solo campo y arregla el descubrimiento de toda la
semana; pedir indexación URL por URL es el complemento, no el mecanismo.

### Medición del 31 ago 2026 — tres días después del reenvío del sitemap

**El informe «Indexación → Páginas» no sirve para medir esto todavía**: marca
«Última actualización 20/8/26», o sea que su 3 indexadas / 4 sin indexar es
anterior al trabajo del 28. Hay que leer la inspección de URL (consulta el
índice en vivo) y el `site:` público.

**Rastreo — funcionó.** Google rastreó las URLs solicitadas **la misma noche
del 28**, horas después de pedirlo:
- `/parasha/ki-tavo-5786/` → último rastreo **28 ago 2026, 19:26:08**
- `/parasha/ki-teitzei-5786/` → último rastreo **28 ago 2026, 19:30:54**

Ambas con Robot de Google para smartphones, «Obtención de página: Correcto»,
rastreo e indexación permitidos. Estado actual: **«Rastreada: actualmente sin
indexar»** — que es el escalón siguiente a «Google no reconoce esta URL», donde
estaban el 28.

**Indexación — primer resultado.** `site:zoharlatinoamerica.site` devuelve hoy
**4 URLs**, una más que el 20 y el 28 de agosto:
1. `/` · 2. `/biblioteca/` · 3. `/parasha/archivo/` · 4. **`/parasha/ree-5786/` ← nueva**

**Reé es la primera parashá individual que entra al índice.** El 28 de agosto su
inspección decía expresamente «Descubierta: actualmente sin indexar», así que
entró en estos tres días. La coincidencia temporal con el reenvío del sitemap y
la solicitud es fuerte, pero es correlación: Google no explica sus decisiones.

**Lectura:** el problema de **descubrimiento** está resuelto y demostrado — se
rastrea lo que se pide, en horas. El de **valoración** sigue abierto: seis URLs
rastreadas y aún sin indexar. Ahí no hay palanca técnica; son enlaces y
contenido. Próxima medición útil: cuando «Páginas» refresque su fecha.

---

## Entrega del 2 sep 2026 — Nitzavim-Vayeilej 5786 (última del ciclo)

**Publicada tres días antes del Shabat de la lectura** (5 sep 2026, 23 de
Elul). Permalink: `/parasha/nitzavim-vayelech-5786/`. Cierra la serie de Elul
y el año 5786: el Shabat siguiente es Rosh Hashaná 5787.

**Verificación previa (regla de la casa: ninguna cita de memoria).** Lecturas
y fechas por Hebcal (geonameid 3995465, Monterrey): Devarim 29:9–31:30,
haftará Yeshayahu 61:10–63:9, séptima de consuelo; Leil Selijot al salir ese
mismo Shabat. Posición del Gran Ciclo **leída** de `gran_ciclo_hebreo.db`:
ciclo 305, posición 10/19, cuadrante 4, año común, mazal ♍ Betulá, luna
menguante; y la fila de Rosh Hashaná 5787 (12 sep 2026) confirma **Shabat**,
posición 11/19 y **año bisiesto**. Todas las citas contra la API de Sefaria
antes de escribir: Rashi 29:9 / 29:12 / 29:14 / 30:3 / 31:2 / 31:12, Tanjumá
Nitzavim 1, Bavá Metziá 59b, Jaguigá 3a, Meguilá 29a, Sotá 13b, Mishná Rosh
Hashaná 4:1, Shulján Aruj OJ 428:4 y 588:5, Mishná Berurá 428:8 y 428:10,
Zohar Vayeilej, Yeshayahu 61:10 / 62:4–5 / 63:9.

**Trampa del Zohar, otra vez.** El índice de Sefaria **no tiene sección
Nitzavim** — sí tiene **Vayeilej**, y ahí está el pasaje que da la clave
astronómica de la semana («se recogió el cuerpo del sol y salió el cuerpo de
la luna»). No se forzó la referencia: se citó la sección que existe.

**Hallazgo de calendario que se usó como diferenciador.** Por qué este año son
*dos* parashiot y no una: Nitzavim se lee siempre antes de Rosh Hashaná; si el
año nuevo cae lunes o martes hay dos Shabatot entre Rosh Hashaná y Sukot y hay
que partirlas, si cae más tarde se unen (SA OJ 428:4; MB 428:8). Rosh Hashaná
5787 cae en **Shabat** → se leen juntas. Y como cae en Shabat, **el primer día
no se toca el shofar** (Mishná RH 4:1; SA OJ 588:5), justo cuando la
nemotecnia de la lectura es *kumu utkú*, «levántense y toquen» (MB 428:10).
Es el tipo de dato que sólo sale cruzando la halajá con la fila de la base —
exactamente el activo que el sitio no estaba explotando.

### Bug del motor encontrado y corregido: `nueva-parasha.sh` era un no-op silencioso en CRLF

`parasha/archivo/index.html` y `parasha/ki-tavo-5786/index.html` están en el
árbol de trabajo con **CRLF** (autocrlf), y todas las regex del script anclan
en `\n`. Consecuencias en la primera corrida:

1. **El vaciado del cuerpo no se aplicó**: la página nueva se generó con el
   **texto íntegro de Ki Tavó** bajo el título de Nitzavim, y el script
   reportó «7 marcadores TODO» — ninguno en el cuerpo. Un humano que hubiera
   rellenado esos 7 TODO habría publicado la parashá pasada como si fuera la
   nueva.
2. **El paso 4 no tocó `parasha/archivo/index.html`**: ni ficha nueva, ni
   ItemList, ni quitar «Esta semana» de la entrega saliente. El script imprimió
   «ficha e ItemList actualizados» igual, y «0 TODO» en el archivo — el gate de
   TODO daba verde justamente porque el paso había fallado.

`perl -0pi` no falla cuando la regex no casa, así que todo esto era invisible.

**Corregido en el script:** (a) la saliente se normaliza a LF (`s{\r\n}{\n}g`)
antes de generar la página nueva; (b) las anclas de las ediciones in situ
pasan a `\r?\n`; (c) se añade un **bloque de verificación 4b** que comprueba
las seis marcas esperadas (cuerpo vaciado, banda de archivado, vercel.json,
ensayo, ficha del archivo y sus TODO) y **sale con código 1** enumerando los
pasos que no se aplicaron. La corrida limpia posterior dio 11 TODO en la
página y 3 en el archivo, que es el número correcto.

**Lección para el pipeline:** el gate `grep -n TODO` sólo prueba que se
rellenaron los huecos que el script *logró* abrir. No prueba que el script
haya hecho su trabajo. De ahí el bloque 4b.

---

## Haazinu 5787 — entregada el 13 sep 2026 (Rosh Hashaná II), 6 días antes del Shabat

**Qué semana era.** Rosh Hashaná 5787 cayó en Shabat (12 sep), así que la
«parashá de la semana de Rosh Hashaná» no es una lectura del propio Rosh
Hashaná sino la del Shabat siguiente: **Haazinu, 8 de Tishrei, Shabat Shuvá**
(Hebcal leyning: Devarim 32:1–52; haftará Hoshea 14:2–10 + Yoel 2:15–27,
sefaradí Hoshea + Mijá 7:18–20). Primera entrega del año 5787 y primera con
slug de año nuevo: `/parasha/haazinu-5787/`.

**Verificado antes de escribir, sin citas de memoria:**
- Hebcal (geonameid 3995465): Haazinu 19 sep; Tzom Guedaliá lunes 14 sep (no
  desplazado); Yom Kipur lunes 21 sep; Sukot I Shabat 26 sep; Bereshit 10 oct.
- `gran_ciclo_hebreo.db` (leído): 8 Tishrei 5787 → ciclo 305 (AM 5777–5795),
  posición 11/19, cuadrante 4, bisiesto, 385 días; mazal ♎ Moznáim (derivado
  de am_month 7); luna gibosa creciente; 15 Tishrei Shabat luna llena; 15 Nisán
  5787 = jueves 22 abr 2027.
- **Dato «sólo aquí» calculado sobre la base completa:** años que empiezan en
  Shabat y duran 385 días = **283 de 6.004**; el anterior AM 5763 (sáb 7 sep
  2002), el siguiente AM 5814 (sáb 13 sep 2053). 385 es la duración máxima de
  la base (conjunto de longitudes: 353, 354, 355, 383, 384, 385).
- Sefaria: Devarim 32 (JPS + Masorá); Rashi 32:1, 2, 4, 7, 11, 15, 44, 47, 48,
  52; Sifrei Devarim 306 (incluido «los mandamientos dados desde el cielo: el
  cálculo de los bisiestos y la fijación de los meses») y 336; Zohar Haazinu
  (arameo + Soncino) e Idrá Zutá (arameo); Rosh Hashaná 8a, 8b, 16b, 18a;
  Yomá 86a–b; Yerushalmi Peá 1:1 (Rabí Maná: «y si está vacía, es de ustedes»);
  Rambam Hiljot Teshuvá 3:4; Hoshea 14, Yoel 2, Mijá 7.

**Correcciones hechas en la relectura contra las fuentes (antes del commit):**
1. «El único Shabat que cae dentro de los diez días» — falso *este* año: el
   1 de Tishrei también fue Shabat. Retirado.
2. «Ocho siglos después, sin citar el Zohar, el Rambam…» — cronología que la
   entrega no tiene por qué afirmar (y discutible en ambos sentidos). Retirado.
3. «A tres días de Yom Kipur» → dos (Shabat 19 → lunes 21).
4. Rashi 32:11: «la flecha que viene de abajo» y 32:47 «Timná, hija de
   príncipes» no están en Rashi. Reformulados a lo que el texto dice.
5. og:image heredado apuntaba al thumbnail del video de *otra* semana (el mismo
   `pfRQjh97G7o` estaba en 6 entregas). Esta entrega usa `/assets/logo.png`
   hasta que el humano suba el video. Las 6 anteriores no se tocaron.

**Trampa del Zohar, esta vez al revés:** Sefaria sí tiene sección Ha'Azinu, y la
Idrá Zutá es un nodo aparte del índice aunque en las ediciones impresas está
dentro de la parashá. La traducción inglesa de la comunidad de la Idrá Zutá
tiene vacíos los segmentos 1–4 (justo la escena de la muerte de Rabí Shimón):
se tradujo del arameo y sólo lo que dice.

---

## Vezot HaBerajá 5787 — entregada el 26 sep 2026 (Sucot I), 8 días antes de Simjat Torá

**Qué semana era, y por qué esta parashá y no Bereshit.** Entre Yom Kipur y
Bereshit no hay Shabat con parashá ordinaria: Sukot I (26 sep) y Shminí Atzeret
(3 oct) caen ambos en Shabat. La siguiente lectura de una parashá es
**Vezot HaBerajá, en Simjat Torá, domingo 4 oct** (diáspora). Se eligió
entregarla a ella y no adelantar Bereshit dos semanas: (a) es la lectura que
viene de verdad, así que `/parasha/` vuelve a decir la verdad —llevaba una
semana apuntando a Haazinu, ya leída—; (b) cierra la serie de Devarim, que el
sitio comentó completa; (c) Bereshit conserva su semana (entrega siguiente,
slug `bereshit-5787`).

**Verificado antes de escribir, sin citas de memoria:**
- Hebcal (geonameid 3995465): Sukot I–II 26–27 sep; Hoshaná Rabá 2 oct;
  Shminí Atzeret Shabat 3 oct; Simjat Torá domingo 4 oct — Devarim 33:1–34:12,
  Bereshit 1:1–2:3, Bamidbar 29:35–30:1; haftará Yehoshúa 1:1–18; Bereshit
  10 oct (Shabat Majar Jódesh, haftará I Shmuel 20:18–42); Nóaj 17 oct.
- `gran_ciclo_hebreo.db` (leído): 15/22/23/29 Tishrei 5787 → ciclo 305,
  posición 11/19, cuadrante 4, bisiesto; lunas llena / cuarto menguante /
  menguante / menguante; mazal ♎ Moznáim (am_month 7).
- **Datos «sólo aquí» calculados sobre la base completa:** el 23 de Tishrei
  cae viernes 1.915, domingo 1.715, martes 1.684, miércoles 690, **Shabat 0**
  (efecto de *lo ADU Rosh*, SA OJ 428:1); el 22 de Tishrei cae en Shabat en
  1.715 años. 385 es la única longitud de año divisible por 7 (967 años), así
  que 5788 vuelve a empezar en Shabat (2 oct 2027; su Shminí Atzeret, 23 oct
  2027). Pares consecutivos con Rosh Hashaná en Shabat: 283 — coincide con el
  recuento de Haazinu (años de 385 días que empiezan en Shabat), como debe;
  anterior 5763–5764, próximo 5814–5815.
- Sefaria: Devarim 33–34 (JPS); Rashi 33:1, 2, 4, 7; 34:5, 6, 7, 8, 10, 12;
  Rashi Vayikrá 23:36; Sotá 14a; Bavá Batrá 15a; Menajot 30a; Sucá 42a y 55b;
  Meguilá 31a; Shabat 87a; Bereshit Rabá 1:10; SA OJ 428:1; Yehoshúa 1:1–9;
  Zohar Vayejí 57:553–559 (arameo + Soncino) y Emor 43:270–284 (arameo +
  Soncino).

**Trampa del Zohar, tercera variante:** el índice de Sefaria no tiene sección
Vezot HaBerakhah. Se buscó con `api/links` sobre Devarim 33:1, 33:4, 34:5,
34:6, 34:10 y 34:12. Varios enlaces (Terumá 54, Ki Teitzei 17) no tienen
traducción inglesa y son Raaya Mehemna; se descartaron. Se citó Vayejí 57, que
comenta 33:1 y además resuelve 33:7 (Shimón escondido en Yehudá, lo mismo que
Rashi), y Emor 43 para la sucá.

**Correcciones hechas en la relectura (antes del commit):**
1. «En el mismo rollo, sin cerrar la mano, se sigue con Bereshit» y «el mismo
   lector enrolla el final y abre el principio» — falso: Bereshit se lee
   habitualmente en un segundo rollo y por otro lector (el final y el principio
   tienen cada uno su honor). Reformulado a «en la misma mañana».
2. «Al día siguiente empieza Jeshván» (del Shabat 10 oct) — el 30 de Tishrei es
   Rosh Jódesh pero sigue siendo Tishrei; en la base conserva mazal Moznáim.
   Reformulado.
3. «Rabí Meír» objeta en Rashi (vía Sifrei); en Bavá Batrá 15a quien objeta es
   **Rabí Shimón**. Se cita la Guemará con su nombre y se aclara la diferencia.
4. La haftará que prescribe Meguilá 31a («Y se paró Shlomó») no es la que hoy
   se lee (Yehoshúa 1). Se dicen las dos cosas, sin inventar el porqué del cambio.

### Deudas cerradas en la misma sesión
- **og:image heredado** (deuda registrada desde Ki Tavó): las seis entregas
  sin video (Ékev → Nitzavim-Vayeilej) pasan a `/assets/logo.png` en og:image y
  en el `image` del JSON-LD. Commit aparte.
- ItemList del archivo: «Haazinu (5787)» no tenía subtítulo como las demás; se
  corrigió junto con la ficha nueva.

### Pendiente del humano esta semana
1. Checkpoint editorial de Vezot HaBerajá (doctrina y fuentes).
2. **Search Console** (cuenta `zoharlatinoamerica@`): reenviar
   `sitemap.xml` y solicitar indexación de `/parasha/vezot-haberaja-5787/` y
   de `/parasha/haazinu-5787/`. Quitar el `sitemap.rss` muerto (404).
3. Video (guion listo) — publicar jueves 1 o viernes 2 oct. Siguen sin video
   Ékev → Haazinu.
4. Newsletter y guía a miembros, martes 29 o miércoles 30 sep.

---

## Bereshit 5787 — entregada el 2 oct 2026 (Hoshaná Rabá), 8 días antes del Shabat

Primera parashá del ciclo de lectura nuevo. Shabat 10 oct = 29 de Tishrei,
**Shabat Majar Jódesh** (Rosh Jódesh Jeshván domingo 11 y lunes 12).

**Verificado antes de escribir, sin citas de memoria:**
- Hebcal (geonameid 3995465): Bereshit 1:1–6:8; haftará I Shmuel 20:18–42;
  molad de Jeshván domingo 9:43 + 2 jalakim; Rosh Jódesh 11–12 oct; Nóaj 17 oct.
- `gran_ciclo_hebreo.db` (leído): 29–30 Tishrei menguante, 1 Jeshván nueva;
  mazal ♎ Moznáim hasta el 30, ♏ Akráv el 1 de Jeshván; 5787 con 55 Shabatot.
- **Dato «sólo aquí»:** el Shabat de Bereshit (primer Shabat desde el 24 de
  Tishrei) cae el 24 (1.915), 26 (690), 27 (1.684) o 29 (1.715). Sólo el 29 es
  víspera de Rosh Jódesh, y coincide uno a uno con los años de Rosh Hashaná en
  Shabat (1.715, el mismo número de Vezot HaBerajá). La distribución es igual
  en Israel y en la diáspora.
- Sefaria: Rashi 1:1, 1:14, 1:16, 2:2, 3:9, 4:10; Julín 60b (Davidson);
  Mishná Sanhedrín 4:5; Zohar Bereshit 1:1–2 (arameo + traducción de la
  comunidad) y 10:111–116 (arameo + Soncino); I Shmuel 20:18.

**Correcciones en la relectura:**
1. «Niebla» por *kutra* → «humo»: el propio texto vocalizado glosa קוטרא como
   humo (פירוש עשן).
2. Retirada la afirmación «la lectura de 5787 tiene sitio para todas sus
   parashiot»: 55 Shabatot no lo garantiza (fiestas en Shabat, uniones en la
   diáspora) y no se verificó.
3. De Sanhedrín 4:5 se citó la razón de la paz y «las sangres», no la frase
   «quien destruye un alma…»: la versión de Sefaria trae «de Israel», que es
   variante textual discutida; no se fuerza.

### Portal, en la misma sesión
- `/zivug` → `calendario.zoharlatinoamerica.site/zivug` (la herramienta de
  la unión de dos almas); `/carta` y `/mazal` → la carta natal. La tarjeta
  del portal que llamaba «Zivug» a la carta (con la descripción de 10
  dimensiones de v1) pasa a «Carta Natal Hebrea» y Zivug tiene la suya.

### Pendiente del humano esta semana
1. Checkpoint editorial de Bereshit.
2. Search Console: reenviar `sitemap.xml` del portal y enviar el del
   subdominio; pedir indexación de `/parasha/bereshit-5787/`.
3. Video (guion listo) jueves 8 o viernes 9; newsletter martes 6 o miércoles 7.

---

## Nóaj 5787 — entregada el 14 oct 2026 (3 de Marjeshván), 3 días antes del Shabat

Shabat 17 oct = 6 de Marjeshván, primer Shabat del mes. La salida del Shabat
abre la noche del 7 de Marjeshván: en Israel empieza la petición de la lluvia.
Título: «el año en que se detuvo el calendario» (Rashi sobre 8:22: durante el
Diluvio «no sirvieron los astros»).

**Verificado antes de escribir, sin citas de memoria:**
- Hebcal (geonameid 3995465): Bereshit 6:9–11:32; haftará Yeshayahu 54:1–55:5,
  sefaradí 54:1–10; Lej Lejá el 24 oct (Yeshayahu 40:27–41:16). Hebcal **no**
  publica la fecha de *Tal uMatar* en la diáspora: se describió la regla
  (SA OJ 117:1) sin dar fecha civil.
- `gran_ciclo_hebreo.db` (leído): ciclo 305, 11/19, cuarto cuadrante, bisiesto
  de 385; 6 de Marjeshván creciente, cuarto creciente el 7; ♏ Akráv todo el
  mes; 17 de Marjeshván = miércoles 28 oct.
- **Dato «sólo aquí» (1):** Nóaj es siempre el primer Shabat de Marjeshván:
  el 1 (1.915), 3 (690), 4 (1.684) o 6 (1.715). Sólo con el 6 la salida del
  Shabat es la noche del 7 — y son exactamente los años de Rosh Hashaná en
  Shabat (la misma partición que Bereshit y Vezot HaBerajá). Pasó en 5784;
  pasa en 5787 y 5788 (5787 = 55 semanas exactas).
- **Dato «sólo aquí» (2):** del 17 de Marjeshván al 27 del año siguiente,
  inclusive, el calendario fijo da siempre `dias_en_ano + 11`: 364 (602), 365
  (1.459), 366 (1.731), 394 (929), 395 (315), 396 (967) sobre 6.003. Los 365
  de Rashi sólo salen en años de 354 días. 5787 daría 396.
- Sefaria: Bereshit 5:3–28 (suma 1.056) y 7:6; Rashi 6:9, 6:14, 6:16, 7:11,
  8:14, 8:22, 11:1; Rosh Hashaná 11b–12a (Davidson); Mishná Taanit 1:3; SA OJ
  117:1; Avot 5:2; Zohar, Nóaj 9:59, 25:180–183 y 35:290–292 (arameo
  vocalizado + Soncino); Yeshayahu 54:1, 54:9–10.

**Trampa de traducción documentada:** la versión inglesa de Rashi sobre 8:14
(Rosenbaum-Silbermann) dice «the **ten** days»; el hebreo dice **י"א** —
once—. Del 17 al 27 son once días contando los extremos. Se tradujo del hebreo.
Regla: con números, mandar siempre el texto hebreo, no la traducción.

**Correcciones en la relectura (antes del commit):**
1. «Cinco capítulos» → «casi seis»: la lectura va de 6:9 a 11:32.
2. «Las dos cuentas del Diluvio» para la lluvia (luna en Israel, sol en la
   diáspora) era impreciso: Rosh Hashaná 12a distingue la cuenta de los años
   (Rabí Eliézer) y la de las *tekufot* (Rabí Yehoshúa). Reformulado.
3. «Equinoccio de otoño» a secas → «la *tekufá* de Tishrei, el equinoccio
   según el cómputo de los sabios»: el Shulján Aruj habla de la tekufá
   calculada, no de la astronómica.
4. Las 4 páginas con «La guia completa» sin tilde (Ki Tavó, Nitzavim-Vayeilej,
   Haazinu y la nueva) y la plantilla de `nueva-parasha.sh` que lo producía,
   corregidas. El enlace a la Biblioteca de Bereshit y Nóaj apuntaba a
   `#zohar-devarim` (heredado de la plantilla): ahora `#zohar-bereshit`.

### Defecto de datos hallado — corregido el mismo día en la capa de lectura
`eventos_historicos` id 4 — «la Tierra se seca · Noé sale del Arca (27 Jeshvan
AM 1657)» — está guardado en **17 de Tishrei** de 1657 (`am_month=7`), y la
columna `dias.historical` lo repite en esa fila. El 27 de Jeshván de 1657 está
vacío. 40 días de error. No se citó en la página. Registrado en `CLAUDE.md`
(raíz de Zivug) como deuda: auditar las 70 filas de `eventos_historicos`
contra sus propios textos antes de exponerlas como «historia».

**Actualización 14 oct (misma sesión):** auditadas las 70 filas; 24 estaban en
un día equivocado y 14 tenían texto falso o impreciso (la Primera Cruzada no
cayó en Tishá BeAv sino el 23 de Tamuz; el eclipse de 2024 fue el 29 de Adar
II, no el 1 de Nisán). De paso, `greg_str` etiquetaba mal todo año anterior a
la era común (un año corrido). Corregido en lectura (`hebrew_historicos.py`,
`hebrew_civil.py`), auditado (`auditoria_calendario.py`, parte 3) y desplegado
al backend. La guía de Nóaj llevaba esa fecha mal («9 oct 2105 AEC»):
corregida a 27 oct 2106 AEC juliano / 9 oct gregoriano proléptico.

### Pendiente del humano esta semana
1. Checkpoint editorial de Nóaj (doctrina y fuentes).
2. Search Console: reenviar `sitemap.xml` y solicitar indexación de
   `/parasha/noach-5787/`.
3. Video (guion listo) jueves 15 o viernes 16; newsletter hoy o mañana.
4. Siguen sin video Ékev → Bereshit.

### Video de Nóaj incorporado (20 oct 2026)
`P7rQxzU-pi4` — «parashá NoajZohar Parashá Nóaj - El misterio del tiempo en el
arca…», publicado el 17 oct 22:41 UTC (el archivo local dura 11:07). Mismo
patrón: iframe *nocookie*, `VideoObject` en `@graph`, og:image al thumbnail.
YouTube aún no genera `maxresdefault` ni `sddefault` (404): se usa
`hqdefault`. Se corrigió de paso el handle «@zoharlatinoamerica» (404) por
`@zoharlatinoamerica8687` en los enlaces de Devarim y Vaetchanan.

Detectado en YouTube (paso del humano): el título lleva pegado
«parashá NoajZohar…» y la descripción tiene dos enlaces rotos por el
autocorrector (`#herramientasinalámbricas`, `#sostenitoridigiuseppeconte`);
deben ser `/#herramientas` y `/#sosten`, y el del comentario conviene que
apunte a la URL permanente `/parasha/noach-5787/`.

## Lej Lejá 5787 — entregada el 24 oct 2026 (13 de Marjeshván), el mismo Shabat de la lectura

Shabat 24 oct = 13 de Marjeshván, segundo Shabat del mes. **Entrega atrasada:**
se pidió y se publicó el mismo día de la lectura (lección de Reé: publicar igual
en cuanto se pueda; `datePublished` lleva la fecha real). Título: «un nombre
nuevo cambia el mazal» (Rashi sobre 15:5). Es la parashá que discute de frente
la astrología, en un sitio que ofrece carta natal: la página lo dice y da el
marco (Rabí Janiná y Rabí Yojanán, Rosh Hashaná 16b).

**Verificado antes de escribir, sin citas de memoria:**
- Hebcal (geonameid 3995465): Bereshit 12:1–17:27; haftará Yeshayahu
  40:27–41:16 — Sefaria confirma que es **igual en el rito sefaradí**. Havdalá
  Monterrey 18:40. Siguiente: Vayerá, 20 de Marjeshván (31 oct), Bereshit
  18:1–22:24.
- `gran_ciclo_hebreo.db` (leído): ciclo 305, 11/19, cuarto cuadrante, bisiesto
  de 385; 13 de Marjeshván gibosa creciente, llena el 14–15; ♏ Akráv.
- **Dato «sólo aquí» (1):** Lej Lejá es siempre el segundo Shabat de
  Marjeshván: 8 (1.915, RH jueves), 10 (690, martes), 11 (1.684, lunes) o 13
  (1.715, Shabat). Antes 5784; después 5788.
- **Dato «sólo aquí» (2):** 15 Nisán AM 2018 (pacto entre las piezas, Seder
  Olam: Avraham de 70) → 15 Nisán AM 2448 (Éxodo) = **157.045 días = 22.435
  semanas exactas = 5.318 lunaciones**; los dos en martes. Yitzjak (15 Nisán
  2048) cae en jueves; de ahí al Éxodo, 146.088 días.
- **Contraste declarado en la página:** Shabat 87b dice que el día del Éxodo
  fue jueves; la proyección da martes. Se publicó así, con la razón (meses por
  observación; la misma página discute si Iyar se alargó).
- Sefaria: Bereshit 12:1–5, 14:13, 15:1–6, 15:12–14, 16:16, 17:1, 17:5,
  17:15–16, 17:24–27, 18:1–2, 21:5; Shemot 12:40–41; Rashi sobre Bereshit
  12:1, 12:2, 12:5, 14:13, 15:5, 15:13 y sobre Shemot 12:40–41; Rashi sobre
  Yeshayahu 41:2; Bereshit Rabá 39:1; Shabat 87b, 156a–b; Rosh Hashaná 11a,
  16b; Bavá Batrá 16b; Seder Olam Rabá 1; Zohar, Lej Lejá 1:1–3, 3:13–16,
  5:22–25, 7:35, 8:49, 9:62; Zohar, Vayerá 34:504; Avot 5:3; Yirmiyahu 10:2;
  Tehilim 45:8; Yeshayahu 40:26–31, 41:1–16.

**Trampas de traducción documentadas:**
1. Zohar, Lej Lejá 3:14: la traducción comunitaria de Sefaria dice que las
   «cien llaves de bendiciones» son *para cada día* y que equivalen al valor de
   *lej lejá*. El arameo sólo dice **מאה מפתחאן דברכאן**. La guía lo advierte;
   el cien de *lej lejá* se citó de 9:62, donde sí está.
2. Bereshit Rabá 39:1, *birá dolékét*: la traducción de Sefaria pone «un
   edificio con una vela encendida». El hebreo admite «iluminado» o «en
   llamas»; la página da las dos.
3. Sefaria cuelga de **Rashi sobre 12:2** los comentarios a «de tu tierra» y
   «que te mostraré», que explican palabras de 12:1. Se citan como «12:1–2».

**Bug del motor encontrado y corregido: `nueva-parasha.sh` heredaba el video.**
La primera corrida dejó en la página nueva el `VideoObject` de Nóaj, la
referencia `"video"` del Article, la miniatura de YouTube en `og:image` y el
`dateModified` de la saliente. Habría publicado a Google un video de otra
parashá. Ahora el script quita el `VideoObject` y la referencia, vuelve
`og:image` al logo, pone `dateModified` = hoy, y el bloque 4b **falla** si
queda `VideoObject`, `img.youtube.com` o `youtube-nocookie` en la página nueva.
Probado con la entrega real (se deshizo la primera corrida y se repitió).
Trampa al arreglarlo: en Perl, `[^}]` dentro de `s{…}{…}` rompe el
delimitador; esas tres sustituciones usan `s#…#…#`.

### Pendiente del humano esta semana
1. Checkpoint editorial de Lej Lejá (doctrina y fuentes), sobre todo la
   sección de la carta natal: es la primera vez que la página habla de la
   herramienta del propio sitio.
2. Search Console: reenviar `sitemap.xml` y solicitar indexación de
   `/parasha/lech-lecha-5787/`.
3. Video (guion listo) cuando se pueda; newsletter al salir el Shabat o el
   domingo.
4. Siguen sin video Ékev → Bereshit, y Lej Lejá.
5. Vayerá 5787 (31 oct): pedirla **a principios de semana**.

## Vayerá 5787 — entregada el 30 oct 2026 (19 de Marjeshván), víspera del Shabat

Shabat 31 oct = 20 de Marjeshván, tercer Shabat del mes. Pedida el viernes y
publicada el mismo viernes, antes del encendido de velas (17:43 en Monterrey):
un día antes de la lectura, mejor que Lej Lejá. Título: «la hora señalada»
(*la-moed*, Bereshit 18:14). El eje de esta entrega es el tiempo: el sol sacado
de su estuche, la fiesta del anuncio, la hora de Sedom y el día del shofar.

**Verificado antes de escribir, sin citas de memoria:**
- Hebcal (geonameid 3995465): Bereshit 18:1–22:24; haftará Melajim II
  4:1–37, **sefaradíes 4:1–23** (Sefaria da 4:1–37). Velas 17:43, Havdalá
  18:35. Siguiente: Jayé Sará, 27 de Marjeshván (7 nov), Bereshit 23:1–25:18.
- `gran_ciclo_hebreo.db` (leído): ciclo 305, 11/19, cuarto cuadrante,
  bisiesto de 385; 20 de Marjeshván gibosa menguante; ♏ Akráv. 1 Tishrei 5787
  = Shabat 12 sep 2026.
- **Dato «sólo aquí» (1):** Vayerá cae siempre en el tercer Shabat de
  Marjeshván: 15 (1.915, RH jueves), 17 (690, martes), 18 (1.684, lunes) o 20
  (1.715, Shabat).
- **Dato «sólo aquí» (2), el central:** el 1 de Tishrei cae en Shabat en
  1.715 años (sin shofar el día de Sará, Bereshit 21); el 2 de Tishrei
  (atadura, Bereshit 22) **0 de 6.004** en Shabat: viernes 1.915, domingo
  1.715, martes 1.684, miércoles 690. Lo garantiza *lo AD"U Rosh*. RH en
  Shabat: 5781, 5784, 5787, 5788, 5791, 5794, 5801, 5808.
- **Dato (3):** el 16 de Nisán es gibosa menguante en 6.004 de 6.004 años;
  apoya la lectura astronómica de Bereshit Rabá 50:12 (sol y luna a la vez al
  amanecer).
- **Contraste declarado en la página:** Rosh Hashaná 11a: *otá shaná meubéret
  haytá*. En la proyección AM 2048 (Yitzjak) es común (355 días; Sukot→Pésaj
  178 días); el bisiesto es AM 2047 (384; 207 días). Pésaj 2047→2048 = 355.
  `greg_str` de esas filas no se usó: es el campo legado, con un año de
  desfase en AEC.
- Sefaria (hebreo + inglés): Bereshit 18:1–2, 18:10–14, 18:25, 19:23–24,
  20:17, 21:1–2, 22:1–2, 22:4, 22:7–8, 22:13–14; Rashi sobre Bereshit 18:1,
  18:2, 18:4, 18:10, 18:13, 18:14, 19:3, 21:1, 22:4, 23:2; Bereshit Rabá 50:12;
  Zohar, Vayerá 1:1–6; Rosh Hashaná 11a (segmentos 13–15) y 16a; Meguilá 31a
  (segmentos 9–10); Mishná Rosh Hashaná 4:1; Sukká 29a (segmento 10); Melajim
  II 4:8–23, 4:32–37.

**Trampa de traducción documentada:** Zohar, Vayerá 1:6. La traducción
inglesa de Sefaria dice «*The time of pruning (zamir) came*». El arameo sólo
dice **בְּשַׁעֲתָא דְּאָמַר לֵיהּ קוּדְשָׁא בְּרִיךְ הוּא דְּיִתְגְּזָר**, «en
la hora en que le dijo que se circuncidara». En 1:3 el mismo Zohar lee
*zamir* como canto. La página da la lectura de la poda (Vayikrá 25:4) como
nuestra.

**El motor funcionó sin tocarlo:** `nueva-parasha.sh` no heredó video
(4b en verde), `dateModified` = hoy; el diff de los 5 archivos se leyó
completo. Se añadió a mano la entrada en `/acerca/` (y su `dateModified`),
que el script no toca. Medición en iframe de 390 px: scrollWidth 375, sin
desborde. Deploy comprobado con curl: `/parasha/` → 307 → vayera-5787 (200).

### Pendiente del humano esta semana
1. Checkpoint editorial de Vayerá (doctrina y fuentes).
2. Search Console: reenviar `sitemap.xml` y solicitar indexación de
   `/parasha/vayera-5787/`.
3. Newsletter **hoy antes de velas** (o el domingo, con «leímos»); video
   cuando se pueda (guion listo).
4. Siguen sin video Ékev → Bereshit, Lej Lejá y Vayerá.
5. Jayé Sará 5787 (7 nov): pedirla **a principios de semana**.

## Jayé Sará 5787 — entregada el 6 nov 2026 (26 de Marjeshván), víspera del Shabat

Shabat 7 nov = 27 de Marjeshván, último Shabat del mes, Shabat Mevarjim
Kislev. Pedida y publicada el viernes antes del encendido de velas (17:38 en
Monterrey). Título: «entrar en los días» (*ba bayamim*, Bereshit 24:1 =
Melajim I 1:1). Eje: los años contados — los de Sará uno por uno, la entrada
de Avraham en los días, la vela que dura de víspera a víspera.

**Verificado antes de escribir, sin citas de memoria:**
- Hebcal (geonameid 3995465): Bereshit 23:1–25:18; haftará Melajim I 1:1–31,
  **igual en ambos ritos** (confirmado también en el calendario de Sefaria con
  `custom=ashkenazi` y `custom=sephardi`). Velas 17:38, Havdalá 18:31. Molad
  Kislev: lunes 22:27 y 3 jalakim. Rosh Jódesh Kislev martes 10 y miércoles 11.
- `gran_ciclo_hebreo.db` (leído): ciclo 305, 11/19, bisiesto de 385
  (Marjeshván de 30); 27 de Marjeshván menguante; ♏ Akráv. Toldot = 4 Kislev.
- **Dato «sólo aquí» (1):** Jayé Sará = Bereshit + 28 días, sólo en 22
  (1.915, RH jueves), 24 (690), 25 (1.684) o 27 (1.715) de Marjeshván.
  Cuando cae el 22, el Shabat siguiente (29) sigue en Marjeshván: Toldot
  bendice Kislev y es víspera de Rosh Jódesh. Jayé Sará = Mevarjim en
  **4.089/6.004**.
- **Dato (2), proyección declarada:** Sará AM 1958→2085 (127 años, de RH a
  RH) = 46.363 días, 1.570 lunas, 46 bisiestos; Avraham AM 1948→2123 =
  63.905 días, 2.164 lunas. Todas las ventanas de 127 años: 1.570 (1.238) o
  1.571 (4.640) lunas, 46.361–46.394 días. AM 2085 y 2123 distan 38 años =
  dos ciclos: ambos posición 14/19, bisiestos de 383.
- Sefaria (hebreo + inglés): Bereshit 17:17, 22:19, 23:1–4, 23:15–16, 24:1,
  24:10–14, 24:16, 24:42, 24:63–67, 25:5, 25:7–9; Rashi sobre Bereshit 23:1,
  23:2, 23:9, 23:16, 24:1, 24:14, 24:39, 24:42, 24:63, 24:67, 25:1, 25:9, 25:20,
  25:30; Bereshit Rabá 58:3; Zohar, Jayé Sará 16:118, 18:140, 19:151–154 y
  Vayejí 22:177 (vía `api/links/Genesis 24:1`); Berajot 26b (segmento 6); Bavá
  Batrá 16b (segmentos 11, 15–17); Sanhedrín 95a (segmento 16); Melajim I
  1:1–6, 1:11–13, 1:28–31.

**Nota de fuentes:** Zohar, Jayé Sará 19:151–154 (Midrash HaNeelam, en
hebreo) **no tiene traducción inglesa en Sefaria**: la traducción es nuestra,
directa del hebreo. Efrón: en 23:16 el mismo versículo trae עֶפְרוֹן (con vav)
y לְעֶפְרֹן (sin vav); Rashi habla del segundo.

**El motor funcionó sin tocarlo:** diff de los 5 archivos leído completo
(archivo, vayera banner, vercel.json, ensayo, sitemap). `/acerca/` a mano.
Medición en iframe de 390 px: scrollWidth 375, sin desborde. Deploy: 
`/parasha/` → 307 → chayei-sara-5787 (200).

### Pendiente del humano esta semana
1. Checkpoint editorial de Jayé Sará (doctrina y fuentes).
2. Search Console: reenviar `sitemap.xml` y solicitar indexación de
   `/parasha/chayei-sara-5787/`.
3. Newsletter **hoy antes de velas** (o el domingo, con «leímos»); video
   cuando se pueda (guion listo).
4. Siguen sin video Ékev → Bereshit, Lej Lejá, Vayerá y Jayé Sará.
5. Toldot 5787 (14 nov, 4 de Kislev): pedirla **a principios de semana**.

## Toldot 5787 — entregada el 13 nov 2026 (3 de Kislev), víspera del Shabat

Shabat 14 nov = 4 de Kislev, primer Shabat del mes, luna creciente. Pedida y
publicada el viernes (velas 17:35 en Monterrey). Título: «la voz y las manos»
(Bereshit 27:22). Eje: lo que no se puede disfrazar — la voz como manera de
pedir (Rashi 27:22), los pozos que se vuelven a cavar, la ceguera de Yitzjak
como su grado (Zohar, Toldot 15:120).

**Verificado antes de escribir, sin citas de memoria:**
- Hebcal (geonameid 3995465): Bereshit 25:19–28:9; haftará Malají 1:1–2:7,
  sin variante sefaradí. Velas 17:35, Havdalá 18:29. Vayetzé = 11 de Kislev,
  y ahí Hebcal **sí** da dos haftarot (Hoshea 12:13–14:10 / 11:7–12:12).
- `gran_ciclo_hebreo.db` (leído): ciclo 305, 11/19, bisiesto de 385;
  4 de Kislev creciente; ♐ Késhet.
- **Dato «sólo aquí» (1):** Toldot = Bereshit + 35 días, sólo en 29 Marjeshván
  (1.915, RH jueves), 2 Kislev (1.681: 991 lunes + 690 martes), 3 (693,
  lunes), 4 (1.108, Shabat con Marjeshván de 30) o 5 (607, Shabat). El 1 de
  Kislev cae en Shabat **0/6.004** (y el 30 de Marjeshván tampoco): Toldot
  nunca es Rosh Jódesh. En los 1.915 del 29 es víspera → *Majar Jódesh*;
  Malají se lee en **4.089/6.004**, los mismos años en que Jayé Sará bendice
  Kislev.
- **Dato (2), proyección declarada:** Yitzjak AM 2048→2228 (65.735 días,
  2.226 lunas). La espera 2088→2108 = 7.325 días, 248 lunas: el **máximo** de
  las 5.984 ventanas de 20 años (7.292–7.325). Bendición AM 2171 (Yitzjak 123,
  Rashi 27:2; Yaakov 63, Rashi 28:9) → muerte 2228: 57 años = 3 ciclos, 705
  lunas, 20.818 días; ambos años en 5/19. Todas las ventanas de 57 años
  (5.947) tienen 705 lunas.
- Sefaria (hebreo + inglés): Bereshit 25:19–34, 26:1–5, 26:12–22, 26:34–35,
  27:1–4, 27:15–16, 27:18–41, 28:1–11, 35:28; Rashi sobre Bereshit 25:19–34,
  26:12–35, 27:1–40, 28:5, 28:9–11; Bereshit Rabá 63:10, 65:16, 65:20;
  Zohar, Toldot 14:106, 14:111, 15:118–120, 16:122, 17:135, 19:144–151 (vía
  `api/links/`); Bavá Batrá 16b (segmentos 11–13); Meguilá 17a (segmentos
  3–6); Malají 1:1–2:7; Shmuel I 20:18.

**Notas de fuentes:**
- Las citas del Zohar se tradujeron **del arameo**, no de la versión inglesa
  de Sefaria (que resume).
- *Avnimos HaGardí* (Bereshit Rabá 65:20): Sefaria traduce «the weaver»;
  otros lo identifican con Enómao de Gadara. Se dejó el nombre sin traducir.
- Rashi 27:27 remite a Taanit 29b para el campo de manzanos; **no localicé el
  segmento en Sefaria** (29b:8–16 trata de Tishá BeAv), así que la página cita
  sólo a Rashi y al Zohar, Toldot 17:135. No se cita Taanit.
- Rashi 27:3 lee *telyejá* como «tu espada»; por eso la página cita el
  versículo como «tus armas… y tu arco», sin «aljaba».
- El enlace mazal Késhet ↔ «tu arco» (27:3) es observación nuestra, no cita.
- «Según la costumbre extendida» para *Majar Jódesh*: es la práctica general,
  no se verificó rito por rito.

**El motor funcionó sin tocarlo:** diff de los 5 archivos leído (archivo,
banda de Jayé Sará, vercel.json, ensayo, sitemap). `/acerca/` a mano.
**Incidencia de entorno:** la herramienta Bash dejó de arrancar a media sesión
(«bash.exe not found»); el script se corrió desde PowerShell con
`C:\Program Files\Git\usr\bin\bash.exe` y ese directorio al frente del PATH.

### Pendiente del humano esta semana
1. Checkpoint editorial de Toldot (doctrina y fuentes).
2. Search Console: reenviar `sitemap.xml` y solicitar indexación de
   `/parasha/toldot-5787/`.
3. Newsletter **hoy antes de velas** (o el domingo, con «leímos»); video
   cuando se pueda (guion listo).
4. Siguen sin video Ékev → Bereshit, Lej Lejá, Vayerá, Jayé Sará y Toldot.
5. Vayetzé 5787 (21 nov, 11 de Kislev): pedirla **a principios de semana**.

## Vayetzé 5787 — entregada el 20 nov 2026 (10 de Kislev), víspera del Shabat

**Se pidió el mismo viernes** («ya vamos tarde»); publicada antes de velas
(17:32). La lección de Reé sigue en pie: pedirla el lunes o martes.

`/parasha/vayetze-5787/` — «Vayetzé: la piedra y la escalera», ~2.900
palabras. Secciones: «Y salió Yaakov», «Y llegó al lugar», La escalera, «Y yo
no lo sabía», «Como unos pocos días», Las señales, Veinte años, recuadro del
Gran Ciclo, las dos haftarot de Hoshea, avance de Vayishlaj.

**Verificado:**
- Hebcal (geonameid 3995465): Vayetzei 21 nov = 11 Kislev 5787; Gen
  28:10–32:3; haftará Hoshea 12:13–14:10, sefaradí 11:7–12:12; velas 17:32,
  Havdalá 18:27. Vayishlaj 28 nov = 18 Kislev, Gen 32:4–36:43, Ovadia 1:1–21.
- gran_ciclo_hebreo.db (sólo lectura): 21 nov 2026 = Shabat 11 Kislev 5787,
  ciclo 305, 11/19, 385 días, gibosa creciente, ♐ Késhet. Vayetzé cae 6 Kislev
  599 · 7 → 1.316 · 9 → 1.681 · 10 → 693 · 11 → 1.108 · 12 → 607; nunca el 8.
  AM 2185→2205: 7.324 días, 248 lunas; 2185 = 19/19 del ciclo #115, 2205 =
  1/19 del #117 → ciclo #116 completo. AM 2185→2192: 2.569 días = 367 semanas,
  87 lunas (ventanas de 7 años: 2.538–2.571). AM 2192→2199: 2.539 días;
  2199→2205: 2.216 días. Cronología: Rashi sobre Bereshit 28:9 (63 + 14).
- Sefaria API v3, hebreo y no sólo inglés: Rashi sobre Bereshit 28:9–12,
  28:16–17, 29:11, 29:17, 29:25, 29:34–35, 30:1–2, 30:22, 30:25, 31:7, 32:2–3;
  Bereshit 28:12–17, 28:20–22, 29:20, 29:35, 31:40–41, 32:1–3; Hoshea 11:8–9,
  12:4–5, 12:13–14, 14:2–3, 14:10; Zohar, Vayetzé 1:1, 1:2, 7:42, 10:66–67,
  17:140 (vía `api/links`).

**Notas de fuentes:**
- Zohar traducido del arameo. Vayetzé 7:42 (rey y reina, lecho de piedras)
  se citó sólo en su sentido literal; 10:66–67 (lectura sobre el pacto) no se
  usó.
- Rashi 29:17 cita en hebreo Bavá Batrá 123a; el inglés de Sefaria pone
  Bereshit Rabá 70:16. Se citó Bavá Batrá.
- Bereshit Rabá 68:6 y 68:12 son las referencias que da el inglés de Sefaria
  para Rashi 28:10 y 28:12; el hebreo de Rashi no las nombra.
- Corrección propia antes de publicar: «¿acaso así hizo tu padre con tu
  madre?» (Rashi 30:1) es Rajel hablando a Yaakov, no una pregunta de los
  sabios; la respuesta de Yaakov es Rashi 30:2.
- «Avraham de mañana, Yitzjak de tarde» viene de Berajot 26b; Rashi 28:11
  sólo menciona Arvit.

**Entorno:** los ayudantes del scratchpad de la sesión anterior ya no
estaban. Sefaria devolvió **403 a Python con User-Agent «Mozilla/5.0»**; con
un User-Agent genérico propio funciona (curl también). El motor
`nueva-parasha.sh` funcionó sin tocarlo (diff de 5 ficheros leído); `/acerca/`
a mano.

### Pendiente del humano esta semana
1. Checkpoint editorial de Vayetzé (y de Toldot, si quedó pendiente).
2. Search Console: reenviar `sitemap.xml` y solicitar indexación de
   `/parasha/vayetze-5787/`.
3. Newsletter **hoy antes de velas** (o el domingo, con «leímos»); video
   cuando se pueda (guion listo).
4. Siguen sin video Ékev → Bereshit, Lej Lejá, Vayerá, Jayé Sará, Toldot y
   Vayetzé.
5. Vayishlaj 5787 (28 nov, 18 de Kislev): pedirla **el lunes 23**.

## Vayishlaj 5787 — entregada el 27 nov 2026 (17 de Kislev), víspera del Shabat

**Se pidió el mismo viernes** («desarrolla y publica la parasha de la semana»);
publicada antes de velas (17:31). Tercera semana seguida pedida la víspera.

`/parasha/vayishlach-5787/` — «Vayishlaj: el sol que salió para él», ~3.500
palabras de comentario. Secciones: «Y envió Yaakov mensajeros», «Y temió
Yaakov», «Y quedó Yaakov solo», «Déjame, que sube el alba», «Y le salió el
sol», Cara a cara, «Y llegó Yaakov entero» (con Shejem, breve), Bet El otra
vez, Rajel en el camino (+ Yitzjak y los reyes de Edom), recuadro del Gran
Ciclo, haftará de Ovadia, avance de Vayeshev/Janucá.

**Verificado:**
- Hebcal (geonameid 3995465): Vayishlach 28 nov = 18 Kislev 5787; Gen
  32:4–36:43; haftará Ovadia 1:1–21 (misma en diáspora e Israel, sin variante
  sefaradí); velas 17:31, Havdalá 18:26. Vayeshev 5 dic = 25 Kislev, Janucá I
  en Shabat; Gen 37:1–40:23 + Núm 7:1–17; haftará Zejariá 2:14–4:7.
- gran_ciclo_hebreo.db (sólo lectura): 28 nov 2026 = Shabat 18 Kislev 5787,
  ciclo 305, 11/19, 385 días, gibosa menguante, ♐ Késhet. Vayishlaj (Shabat en
  13–19 Kislev, uno por año en los 6.004): 13 → 599 · 14 → 1.316 · 16 → 1.681
  · 17 → 693 · 18 → 1.108 · 19 → 607; nunca el 15. 25 Kislev por día: lunes
  1.681, miércoles 1.316, Shabat 1.108, domingo 693, viernes 607, jueves 599,
  martes 0. 18 Kislev en Shabat: todos con RH en Shabat, 825 de 355 días + 283
  de 385. Janucá I en Shabat: 5770 (12 dic 2009), 5787 (5 dic 2026), 5788 (25
  dic 2027), 5791, 5794. AM 2205: ciclo 117, 1/19, 355 días, RH Shabat, 18
  Kislev Shabat. AM 2228: ciclo 118, 5/19.
- Sefaria API v3, hebreo: Rashi sobre Bereshit 32:4, 5, 8, 9, 11, 25, 27, 29,
  32, 33; 33:4, 9, 10, 11, 17, 18; 35:8, 18, 29; 48:7; Rashi sobre Ovadia 1:1 y
  1:20; Bereshit 32:4–13, 32:23–33, 33:1–11, 33:18, 34:30–31, 35:1, 35:9–20,
  35:14, 35:27–29, 36:31–39, 49:5–7; Yirmiyahu 31:14–16; Tehilim 91:11; Malají
  3:20; Melajim I 18:4; Hoshea 12:4–5; Ovadia 1:1–4, 1:15–21; Julín 91a:22–23,
  91b:13; Shabat 33b:10; Sanhedrín 39b:12–16; Targum Yonatán sobre Ovadia 1:20;
  Zohar, Vayishlaj 1:1–3 y 1:10–12 (vía `api/links`); SA OJ 679:1.

**Notas de fuentes:**
- Rashi 32:32 (el sol que devuelve las horas): el inglés de Sefaria remite a
  Sanhedrín; el hebreo de Rashi no nombra tratado. Se citó sólo Rashi.
- Rashi 33:10: el inglés pone Sotá 41b; el hebreo no lo nombra. No se citó.
- Rashi sobre Ovadia 1:1: el hebreo no nombra Sanhedrín 39b; se cotejó la
  Guemará directamente (39b:12–16) y se citaron las dos.
- Los reyes de Edom en la Idra y el Arí se citaron como **referencia general**
  (sin pasaje cotejado); en la guía queda la advertencia.
- «Zohar, Vayishlaj 1:11» (blanco y rojo) sólo en la guía de miembros.

**Corrección de paso:** en `/acerca/` Vayetzé había quedado debajo de Toldot en
la lista «de la más reciente a la primera»; corregido con la entrada nueva.
`nueva-parasha.sh` no toca `/acerca/`; sigue siendo paso manual.

### Pendiente del humano esta semana
1. Checkpoint editorial de Vayishlaj (y de Vayetzé, si quedó pendiente).
2. Search Console: reenviar `sitemap.xml` y solicitar indexación de
   `/parasha/vayishlach-5787/`.
3. Newsletter **hoy antes de velas** (o el domingo, con «leímos»); video
   cuando se pueda (guion listo).
4. Siguen sin video Ékev → Bereshit, Lej Lejá, Vayerá, Jayé Sará, Toldot,
   Vayetzé y Vayishlaj.
5. Vayeshev 5787 (5 dic, 25 de Kislev, Janucá I en Shabat): pedirla **el lunes
   30 de noviembre**.

## Vayeshev 5787 — entregada el 3 dic 2026 (22 de Kislev), dos días antes del Shabat

**Se pidió el jueves 3** («procede con el despliegue completo y detallado de la
parasha de la semana»), tres días después de lo previsto (lunes 30), pero dos
días antes del Shabat: es la primera entrega en cuatro semanas que no sale la
víspera.

`/parasha/vayeshev-5787/` — «Vayeshev: la chispa y el pozo», ~4.000 palabras
de comentario. Secciones: «Y se asentó Yaakov», «Éstas son las generaciones de
Yaakov: Yosef», La túnica, El sol, la luna y once estrellas, «A mis hermanos
busco», El pozo vacío, «Reconoce, por favor», Yehudá y Tamar (sobrio), «Y fue
el Eterno con Yosef», Los sueños ajenos, Janucá: la chispa en el umbral,
recuadro del Gran Ciclo, haftará de Zejariá, avance de Miketz.

**Verificado:**
- Hebcal (geonameid 3995465): Vayeshev 5 dic = 25 Kislev 5787, Janucá I;
  Gen 37:1–40:23; maftir Núm 7:1–17; haftará Zejariá 2:14–4:7; velas viernes 4
  a las 17:32 (Janucá: 1 vela, misma hora), Havdalá 18:27. Mevarjim Tevet:
  molad miércoles 11:11 y 4 jalakim; Rosh Jódesh jue 10 y vie 11 dic. Miketz
  12 dic = 2 Tevet, Janucá VIII; Gen 41:1–44:17 + Núm 7:54–8:4; haftará
  I Melajim 7:40–50.
- gran_ciclo_hebreo.db (sólo lectura): 5 dic 2026 = Shabat 25 Kislev 5787,
  ciclo 305, 11/19, bisiesto, 🌘 menguante, ♐ Késhet. Kislev de 30 días en
  4.472 años, de 29 en 1.532. Vayeshev (Shabat en 20–26 Kislev, uno por año):
  20 → 599 · 21 → 1.316 · 23 → 1.681 · 24 → 693 · 25 → 1.108 · 26 → 607; nunca
  el 22. **Vayeshev en Janucá (25 o 26) = 1.715 años, conjunto idéntico al de
  RH en Shabat** (comparado año por año). Shabatot dentro de Janucá: 1 en
  4.896 años, 2 en 1.108. Intervalos entre años con dos: 1 (167), 3 (540),
  4 (113), 7 (45), 10 (46), 13 (84), 14 (20), 17 (77), 20 (15); 5770→5787 =
  17. Miketz: 27 Kislev 599 · 28 → 1.316 · 30 → 1.681 · 2 Tevet → 1.801 (en
  Janucá) · 4 Tevet → 607 (fuera de Janucá). Shabat Rosh Jódesh en Janucá
  sólo el 30 de Kislev (1.681); 1 y 3 de Tevet en Shabat: 0/6.004.
  Proyección (cronología de Rashi): 2108 (111, 18/19) · 2199 (116, 14/19,
  bisiesto) · 2216 (117, 12/19) · 2238 (118, 15/19) · 2255 (119, 13/19).
  jdn_inicio: 2199→2216 = 6.232 días, 2238→2255 = 6.202, 2216→2238 = 8.031.
- Sefaria API v3, hebreo/arameo: Rashi sobre Bereshit 37:1, 2, 3, 4, 10, 11,
  14, 15, 17, 24, 25, 34, 35; 38:1, 25, 26, 29; 39:1, 11; 40:23; 41:45;
  Bereshit 37:2–4, 9–11, 15–17, 26–27, 32–33; 38:25–26; 39:2–3, 9; 40:8, 14,
  23; 41:46; 47:9, 28; Rut 4:18–22; Tehilim 34:20; Zejariá 2:14, 3:2, 4:2–3,
  4:6–7; I Melajim 7:49; Shabat 10b:7, 21b:9–12, 22a:1–6, 23b:3–4; Meguilá
  17a:6; Sotá 10b:6–7; Berajot 55a:16; Zohar, Vayeshev 1:1, 2:21, 2:24, 6:79,
  13:1, 13:8 (vía `api/links` + búsqueda en la sección); SA OJ 671:7, 672:2,
  679:1, 684:1–3.

**Notas de fuentes:**
- **Shabat 21b–22a como eje:** la respuesta a «¿mai Janucá?» va seguida de la
  mishná del camello cargado de lino (la imagen de Rashi sobre 37:1), y la ley
  de la vela a más de 20 codos va seguida del pozo vacío (Rashi sobre 37:24).
  Las dos adyacencias se leyeron en el texto, no se infirieron.
- El Zohar Vayeshev 1:1 pone «(תהלים לה)» para «רבות רעות צדיק»; el versículo
  es Tehilim 34:20 en la numeración estándar. Se citó 34:20.
- Rashi 37:2 y 37:35: el inglés de Sefaria da Bereshit Rabá 84:5–6 y 84:20.
  Se citó «Bereshit Rabá 84» y «84:20».
- Rashi 37:10: el hebreo dice «רבותינו למדו»; se cotejó Berajot 55a
  directamente (Rabí Shimón bar Yojái) y sólo va en la guía.
- Yosef = Yesod: doctrina general de la escuela, presentada como tal.
- La coincidencia «17 años sin dos Shabatot de Janucá / Yosef de 17» va marcada
  explícitamente como coincidencia del calendario.

**Primer intento de cálculo perdido:** la primera consulta en segundo plano
sobre la base terminó sin salida (el proceso no apareció). Se relanzó en primer
plano con `python -u` y un solo `SELECT` de Kislev/Tevet (352.704 filas, 3 s).

### Pendiente del humano esta semana
1. Checkpoint editorial de Vayeshev (y de Vayishlaj, si quedó pendiente).
2. Search Console: reenviar `sitemap.xml` y solicitar indexación de
   `/parasha/vayeshev-5787/`.
3. Newsletter **jueves 3 o viernes 4 antes de velas** (o el domingo 6, con
   «leímos»); video cuando se pueda, cualquier día de Janucá (guion listo).
4. Siguen sin video Ékev → Bereshit, Lej Lejá, Vayerá, Jayé Sará, Toldot,
   Vayetzé, Vayishlaj y Vayeshev.
5. Miketz 5787 (12 dic, 2 de Tevet, Janucá VIII en Shabat): pedirla **el lunes
   7 de diciembre**.

## Miketz 5787 — entregada el 11 dic 2026 (1 de Tevet), víspera del Shabat

**Se pidió el viernes 11** («prepara y publica la parasha»), cuatro días después
de lo previsto (lunes 7). Publicada la misma víspera, antes de velas.

`/parasha/miketz-5787/` — «Miketz: el fin del olvido». Secciones: «Al cabo de
dos años», El río, «No había quien los interpretara para el faraón», «Lo
sacaron deprisa del pozo», «No yo», «Me hizo olvidar», «¿Por qué se miran?»,
«Y Yosef los reconoció, y ellos no lo reconocieron», «Que el Dios Shadai les
dé misericordia», La copa, Zot Janucá: la octava luz, recuadro del Gran Ciclo,
haftará de las lámparas de Shlomó, avance de Vayigash.

**Verificado:**
- Hebcal (geonameid 3995465): Miketz 12 dic = 2 Tevet 5787, Janucá VIII;
  Gen 41:1–44:17; maftir Núm 7:54–8:4; haftará I Melajim 7:40–50; velas
  viernes 11 a las 17:33 (Janucá: 8 velas, misma hora), Havdalá 18:29.
  Vayigash 19 dic = 9 Tevet, Gen 44:18–47:27, haftará Yejezkel 37:15–28;
  10 de Tevet domingo 20.
- gran_ciclo_hebreo.db (sólo lectura): 12 dic 2026 = Shabat 2 Tevet 5787,
  ciclo 305, 11/19, bisiesto, 🌒 creciente, mazal ♑ Gdí; 30 Kislev 5787 y
  5788 en jueves (Kislev de 30). Miketz (Shabat siguiente a Vayeshev):
  27 Kislev 599 · 28 → 1.316 · 30 → 1.681 · 2 Tevet → 1.801 (1.108 día VIII
  con Kislev de 30, 693 día VII con Kislev de 29) · 4 Tevet → 607 (fuera).
  **En Janucá 5.397/6.004**; nunca día V (29 Kislev en Shabat: 0). Día VIII
  cerca: 5770, 5787, 5788, 5791, 5794, 5811. Proyección: AM 2229 (posición 6 del
  ciclo #118, bisiesto); abundancia 2229→2236 = 2.569 días =
  367 semanas (bisiestos en posiciones 6, 8, 11); hambre 2236→2243 = 2.569 =
  367 (14, 17, 19). Iguales al día.
- Sefaria API v3, hebreo/arameo: Bereshit 41:1, 8, 13, 14, 16, 25, 32, 38,
  39, 42, 45, 46, 50, 51–52, 55; 42:1, 8, 9, 21–22, 24; 43:14, 30; 44:2, 16;
  Rashi sobre Bereshit 41:1, 8, 13, 14, 16, 32, 39, 45, 50; 42:1, 8, 21, 24;
  43:14, 30; 44:16; 47:19; Iyov 28:3; Bamidbar 7:84, 8:2 con Rashi y Ramban;
  I Melajim 7:40, 48–50; Meguilá 31a; Taanit 11a; Shabat 21b; Berajot 55a,
  55b; Zohar, Miketz 1:1–9; SA OJ 684.

**Notas de fuentes:**
- Zohar, Miketz 1:8, «שנתים — דתב דרגא לדרגא דאית ביה זכירה»: el inglés de
  Sefaria parafrasea («symbolic of the two grades»); se tradujo del arameo:
  «que el grado volvió al grado en el que hay recuerdo».
- Zohar, Miketz 1:1 lee el «קץ» de Iyov 28:3 como el lado izquierdo (el
  acusador), no como un final positivo de la oscuridad; la página lo dice así.
- Rashi 41:51 no existe en Sefaria (404): los nombres de Menashé y Efraim se
  citan sólo del versículo.
- Ramban sobre Bamidbar 8:2: la alusión a los Jashmonaim se leyó en hebreo
  (cita la Meguilat Starim de Rabenu Nisim); no se infirió del inglés.
- Rashi 42:24: el hebreo dice «בראשית רבה», el inglés da Tanjuma Yashán para
  la primera parte; se citó «Bereshit Rabá».

### Pendiente del humano esta semana
1. Checkpoint editorial de Miketz (y de Vayeshev, si quedó pendiente).
2. Search Console: reenviar `sitemap.xml` y solicitar indexación de
   `/parasha/miketz-5787/`.
3. Newsletter **hoy viernes 11 antes de velas** (o el domingo 13, con
   «leímos» y sin la línea de las velas); video cuando se pueda (guion listo).
4. Siguen sin video Ékev → Bereshit, Lej Lejá, Vayerá, Jayé Sará, Toldot,
   Vayetzé, Vayishlaj, Vayeshev y Miketz.
5. Vayigash 5787 (19 dic, 9 de Tevet; víspera del 10 de Tevet): pedirla **el
   lunes 14 de diciembre**.

## Metodología y datos reproducibles — 12 dic 2026 (2 de Tevet 5787)

Pedido del dueño: documentar el universo de 6.004 años, la lógica de la
clasificación, la secuencia de años de la proyección y la reproducibilidad.

- **`/metodologia/`** (nueva): universo AM 1–6004 = **316 × 19**, del lunes
  7 oct 3761 a. e. c. (juliano; JDN 347998) al 2 oct 2244; sin muestreo, cada año
  cuenta una vez. Reglas del calendario, advertencia de proyección (antes de
  Hillel II), regla de asignación (Bereshit = primer Shabat después del 22 de
  Tishrei; hasta Miketz no hay uniones, así que la parashá n cae n−1 semanas
  después), tres capas de verificación, tabla de entregas con datos, y por qué
  no se publica la base (el calendario es determinista; acceso a investigadores
  por correo).
- **`/datos/miketz-5787/`**: `reproducir.py` (stdlib, sin la base) +
  `miketz-6004-anos.csv` (6.004 filas) + `proyeccion-yosef.csv` (14 filas).
  El script reprodujo **todas** las cifras publicadas (fechas 599/1.316/1.681/
  1.801/607, 5.397 dentro, día VIII 1.108, próximos 5787/5788/5791, 2.569 + 2.569
  días con 3 + 3 bisiestos, AM 2229 = ciclo 118 posición 6) y su CSV se cruzó
  contra `gran_ciclo_hebreo.db` (fecha hebrea, Shabat, fecha civil, ciclo,
  posición, longitud, bisiesto): **6.004 filas, 0 discrepancias**.
  Detalle de paso: con Kislev de 30 días Miketz cae siempre dentro de Janucá
  (27/28/30 Kislev, 2 Tevet); con 29: 28 Kislev (232), 2 Tevet = día VII (693)
  o 4 Tevet, fuera (607).
- Miketz lleva ahora el desplegable «Cómo se calculó» en el recuadro;
  `nueva-parasha.sh` lo clona con TODO, crea `datos/<slug>-<año>/` y lo verifica
  en el paso 4b. Paso 2b nuevo en PARASHA_PIPELINE.md. `/acerca/` (sección
  «Reproducible sin la base» + pregunta frecuente) y `/llms.txt` actualizados en
  el mismo commit.
- Pendiente de criterio: `/acerca/`, `llms.txt` y la portada dicen que la base
  llega al «2243»; es el año en que empieza AM 6004 (16 sep 2243), que termina el
  2 oct 2244. No se cambió para no desalinearlo del calendario público.

## Vayigash 5787 — entregada el 16 dic 2026 (6 de Tevet), tres días antes del Shabat

- **Lectura:** Shabat 19 dic 2026, 9 de Tevet 5787, víspera del ayuno del 10
  de Tevet (domingo 20). Bereshit 44:18–47:27 · Haftará Yejezkel 37:15–28
  (Hebcal, diáspora e Israel iguales). Velas en Monterrey 17:36; ayuno 6:10–18:25.
- **Gran Ciclo (leído de la base):** ciclo 305, posición 11, bisiesto, luna
  gibosa creciente, mazal ♑ Gdí (derivado de `am_month` = 10).
- **Título:** «Vayigash: cuando los reyes se acercan» (Zohar, Vayigash 2:13:
  *Yehudá es rey y Yosef es rey*), con contrapunto en el 10 de Tevet: el rey
  de Babel que «se apoyó» sobre Jerusalén (Yejezkel 24:2).
- **«Sólo aquí»:** fecha de Vayigash en 6.004 años (4/5/6/7/9/11 de Tevet =
  599/1.084/232/1.681/1.801/607); 10 de Tevet por día de la semana: dom 1.801,
  mar 1.681, vie 1.206, jue 1.084, mié 232, **lun 0, Shabat 0**. Los otros tres
  ayunos (3 Tishrei, 17 Tamuz, 9 Av) caen en viernes 0 veces y en Shabat
  1.915/1.683/1.683. Confirma la segunda frase de Abudraham que cita el Beit
  Yosef (OJ 550: *el 10 de Tevet cae a veces en viernes… los demás ayunos
  nunca*); la primera (no se trasladaría si cayera en Shabat) no llega a
  probarse nunca. Viernes = víspera de Vayigash (607) o de Vayeji (599);
  recientes 5781/5784/5785, próximo 5795 (22 dic 2034).
- **Datos:** `/datos/vayigash-5787/` — `reproducir.py` (núcleo copiado de
  Miketz, sin la base) + `vayigash-6004-anos.csv`. El script **atrapó un error
  mío** antes de publicar: había escrito 5781 y 5785 como los dos viernes más
  recientes y faltaba 5784 (22 dic 2023); se corrigió la cifra esperada y el
  texto. Cruce fila por fila contra `gran_ciclo_hebreo.db` (fecha hebrea y civil
  de Vayigash, Shabat, ciclo, posición, longitud, bisiesto, día de la semana de
  los cuatro ayunos): **6.004 filas, 0 discrepancias**. Fila nueva en
  `/metodologia/#datos` + Dataset JSON-LD; la regla de asignación ahora dice
  «entre Bereshit y Vayeji».
- **Verificado en Sefaria:** Bereshit 37:27; 44:18, 44:30–34; 45:1–5, 45:8,
  45:14, 45:24, 45:26–28; 46:1–4, 46:27–30; 47:7–10, 47:27 · Rashi sobre
  37:34, 44:18, 45:1–5, 45:12, 45:14, 45:24, 45:27, 46:1, 46:4, 46:28, 46:29,
  47:9, 47:10 · Zohar, Vayigash 1, 2, 3, 4 · Jaguigá 4b · Meguilá 16b ·
  Yejezkel 24:1–2, 37:15–28 · Melajim II 25:1 · Zejariá 8:19 · SA OJ 249:4,
  549:1, 550:3 · Mishná Berurá 550:9 · Beit Yosef OJ 550.

**Notas de fuentes:**
- Zohar, Vayigash 1:1–6: el inglés de Sefaria omite las primeras líneas
  (repetición del pasaje de las letras); la guía sólo usa 1:1 y 1:7–9.
- Zohar, Vayigash 3:3 («Yosef fue vendido por causa de Yehudá… y temía que no
  se perdiera») se tradujo del arameo; el inglés lo resume.
- Rashi 45:12 cita Meguilá 16b sólo en la anotación inglesa; se cotejó en la
  Guemará misma (Rabí Elazar, «los ojos de Binyamín» y «cuellos» en plural).
- Rashi 37:34: el hebreo dice «מגילה ט"ז», el inglés «Megillah 17a»; la guía
  pone 16b–17a.

### Pendiente del humano esta semana
1. Checkpoint editorial de Vayigash.
2. Search Console: reenviar `sitemap.xml` y solicitar indexación de
   `/parasha/vayigash-5787/`.
3. Newsletter jueves 17 o viernes 18 antes de velas (o el domingo 20, con
   «leímos»); video cuando se pueda (guion listo; el domingo del ayuno es buen
   día).
4. Siguen sin video Ékev → Bereshit, Lej Lejá, Vayerá, Jayé Sará, Toldot,
   Vayetzé, Vayishlaj, Vayeshev, Miketz y Vayigash.
5. Vayeji 5787 (26 dic, 16 de Tevet; cierra Bereshit): pedirla **el lunes 21
   de diciembre**.

## Facebook — diagnóstico de la caída y piloto (20 dic 2026)

Export de Meta Business Suite, 200 publicaciones (nov 2024 → 12 dic 2026).
Nov–dic 2024: 85 publicaciones (55 reels), 1.648 compartidos. 2026 completo: 34
publicaciones, 84 compartidos, y meses enteros sin publicar (mar–may y ago).
El mismo tema (la lección del Zohar de la parashá) tuvo 54–76 compartidos por
publicación en ene–feb 2025; las parashot de 2026 tienen ~2. Causas: frecuencia,
abandono de reels y video, enlace externo en el cuerpo y primera línea académica.
La portada del sitio queda descartada como causa: los clics de Facebook al sitio son
0–4 al mes. Meta cambió las «visualizaciones» en 2025, así que la comparación se
hace con compartidos e interacciones.

Piloto de 4 semanas desde Vayeji: 4–5 publicaciones por semana derivadas de cada
parashá, enlace en el primer comentario. Medir con un nuevo export el 18-ene-2027.


## Vayeji 5787 — entregada el lunes 21 dic 2026 (5 días antes del Shabat)

`/parasha/vayechi-5787/` — «Vayeji: la parashá cerrada». 16 de Tevet 5787,
Shabat Jazak, cierra Bereshit. Bereshit 47:28–50:26 · Haftará Melajim I 2:1–12.

Verificado:
- Hebcal (3995465): lectura, haftará, velas 17:39, havdalá 18:35.
- Base: 16 Tevet 5787 = JDN astr. 2461401, Shabat, ciclo #305, posición 11,
  bisiesto, luna gibosa menguante, mazal Gdí.
- Sefaria, con el hebreo/arameo: Bereshit 37:2, 47:28–31, 48:10, 48:14–20,
  49:1, 49:8–10, 49:33, 50:15–21, 50:24–26; Shemot 3:16, 33:20; Rashi 47:28,
  47:29, 47:31, 48:14, 48:20, 49:1, 49:33, 50:19, 50:21; Zohar Vayejí 1:1–1:2;
  Pesajim 56a (Reish Lakish y la mishná de Jericó); Taanit 5b; Yirmiyahu 30:10;
  Melajim I 2:1–12. Bereshit Rabá 96:1 verificado el 20 dic.
- Sólo aquí: `datos/vayechi-5787/reproducir.py` sale 0; CSV vs base 6.004
  filas, 0 discrepancias (fecha hebrea y civil, Shabat, ciclo, posición, día
  del 10 de Tevet). {11: 599, 12: 1.084, 13: 232, 14: 1.681, 16: 1.801, 18:
  607}; nunca el 15 ni el 17. Un dato que adiviné mal (la próxima Vayeji tras
  ayuno en viernes) lo atrapó el propio script: es 5795, no 5798.
- Notas de traducción: el inglés de Sefaria del Zohar Vayejí 1:1 añade
  «Jacob's»; Rashi 47:29 trae entre paréntesis las edades (Yitzjak 180,
  Yaakov 147, David 70), «algunas ediciones añaden» según la traducción.

Paquete: página, guía de miembros (4 pasajes sólo en la guía), guion de video,
newsletter, paquete de Facebook y, por primera vez, `PARA_EL_AGENTE_META.txt`
para el agente de Meta (Muse), con sus instrucciones permanentes en
`Fable 5/meta-agente/`.

Estado de la casa el 21 dic: comentarios sin retenidos (1 visible, «Shalom»);
respaldo del VPS del 21 traído a las 21:57 del 20; el certificado de
`api.zoharlatinoamerica.site` ya se renovó (vence 20-mar-2027).

### Boletín: por qué no se distribuye
Las suscripciones llegan por FormSubmit a la bandeja de zoharlatinoamerica@gmail.com
y el envío dependía de que el humano juntara a mano los correos en Gmail cada
semana: nunca se hizo. La lista existe sólo en esa bandeja. Plan: (1) el humano
reconecta el conector de Gmail en Claude Code con esa cuenta; (2) cada semana el
agente cuenta los suscriptores desde los correos de FormSubmit y deja un
**borrador** con el boletín y los suscriptores en CCO; el humano sólo pulsa
«Enviar». Pasar a Brevo/MailerLite cuando la lista pase de ~50.

### Pendiente del humano esta semana
1. Checkpoint editorial de Vayeji.
2. Search Console: reenviar `sitemap.xml`.
3. Pegar `Fable 5/meta-agente/INSTRUCCIONES_PERMANENTES.md` en el agente una vez
   y pasarle `PARA_EL_AGENTE_META.txt` (la primera publicación es hoy a las 19:00).
4. Reconectar Gmail (`/mcp`) para resolver el boletín.
5. Newsletter jueves 24 en la mañana; video cuando se pueda.
6. Shemot 5787 (2 ene 2027, 23 de Tevet): pedirla el lunes 28 de diciembre.


## Shemot 5787 — entregada el lunes 28 dic 2026 (5 días antes del Shabat)

`/parasha/shemot-5787/` — «Shemot: llamados por su nombre». 23 de Tevet 5787,
Shabat Mevarjim Shevat, primer Shabat de Shovavim-Tat (año bisiesto).
Shemot 1:1–6:1 · Haftará Yeshayahu 27:6–28:13; 29:22–23 (sefaradí Yirmiyahu 1:1–2:3).

Verificado:
- Hebcal (3995465): lectura, haftarot, molad de Shevat (jueves 23:55 + 5 p),
  velas 17:44, havdalá 18:40; Vaerá 9 ene = Shabat Rosh Jódesh, haftará Yeshayahu 66.
- Base: 23 Tevet 5787 = JDN astr. 2461408, Shabat, ciclo #305, posición 11,
  bisiesto, luna menguante, mazal Gdí; 1 Shevat = Shabat 9 ene, mazal Dlí.
- Sefaria, con el hebreo/arameo: Shemot 1:1–8, 1:12, 1:15–21, 2:1–3, 2:10–12,
  2:23–25, 3:1–6, 3:11–15, 4:10–14, 5:1–2, 5:22–6:1; Rashi 1:1, 1:8, 1:12, 1:15,
  1:21, 2:2, 2:11, 2:12, 2:25, 3:2, 3:12, 3:14, 3:15, 4:14, 6:1; Sotah 11a:6,
  12a:16–18; Berajot 9b:6–7; Pesajim 50a:20–21; Vayikrá Rabá 1:3 (diez nombres,
  Bat-Yah); Zohar Shemot 1:1–1:5, 3:14, 9:65, 24:233; Yeshayahu 27:6 con Rashi
  («los que vinieron a Egipto»), 40:26; Yirmiyahu 1:4–9; Daniel 12:3; Magen
  Avraham OJ 685 (Shovavim-Tat, ayuno de los jueves en año bisiesto).
- Sólo aquí: `datos/shemot-5787/reproducir.py` sale 0; CSV vs base 6.004 filas,
  0 discrepancias (fecha hebrea y civil, Shabat, ciclo, posición, bisiesto, día
  del 1 de Shevat). {18: 599, 19: 1.084, 20: 232, 21: 1.681, 23: 1.801, 25: 607};
  nunca el 22 ni el 24. Mi primera expectativa del 1 de Shevat en jueves (607)
  era errónea: son 1.206 (Shemot el 18 y el 25); la atrapó el script.
- Nota de traducción: Soncino traduce *zohar de-lá nahará* (Zohar Shemot 1:5)
  como «la luz que no brilla por sí misma» y anota Maljut; el arameo dice
  «que no alumbra».
- Curiosidad sólo en la guía: en bisiestos Shemot nunca cae el 19; en comunes,
  nunca el 20.

Paquete: página, guía (4 pasajes sólo en la guía: Rashi 1:12, 2:12, 3:12, 4:14),
guion, newsletter + `BOLETIN_para_pegar.txt` (envío miércoles 30), Facebook (4
tarjetas revisadas) y `PARA_EL_AGENTE_META.txt` (475/598/743/94/856 caracteres).

Estado de la casa el 28 dic: comentarios sin retenidos ni nuevos en 7 días;
respaldo del VPS traído el 27 a las 22:05 (carpeta 2026-12-28); certificado de
la API vence 20-mar-2027.

### Pendiente del humano esta semana
1. Checkpoint editorial de Shemot.
2. Search Console: reenviar `sitemap.xml`.
3. Pasar `PARA_EL_AGENTE_META.txt` al agente (la primera es hoy a las 19:00)
   y pedirle el informe de la semana de Vayeji.
4. Boletín vía Grok el miércoles 30 en la mañana.
5. Vaerá 5787 (9 ene 2027, 1 de Shevat): pedirla el lunes 4 de enero.

