# Instrucciones para Grok: el boletín semanal

**Cómo se usa:** cada semana le pegas a Grok el recuadro de abajo y adjuntas
(o pegas) el `BOLETIN_para_pegar.txt` de la carpeta de la parashá **y el CSV de
suscriptores** que deja `bash backend/lista_boletin.sh` (Git Bash, en
`~/zivug/Zivug`; queda en `Documentos/boletin-suscriptores-<fecha>.csv`).
Revisa el borrador que deja y envíalo tú.

**Desde el 2026-12-30 las suscripciones nuevas ya no llegan a Gmail:** FormSubmit
dejó de existir y el formulario guarda en nuestro servidor (sólo correo y
fecha). Los suscriptores viejos siguen en los correos de FormSubmit de Gmail;
los nuevos, en el CSV. Grok junta las dos fuentes.

```
Tarea: preparar en Gmail (cuenta zoharlatinoamerica@gmail.com) el BORRADOR del boletín semanal de Zohar Latinoamérica. NO lo envíes: sólo déjalo como borrador.

1. LISTA DE SUSCRIPTORES
   - Fuente 1, el CSV adjunto (columnas creado,correo): toma todas las direcciones de la columna «correo».
   - Fuente 2, Gmail (suscripciones anteriores a diciembre de 2026): busca from:formsubmit.co (incluye todas las carpetas, también archivados) y de cada correo de suscripción saca la dirección del suscriptor (campo «email» del formulario). No uses la dirección de FormSubmit ni la de zoharlatinoamerica@gmail.com.
   - Junta las dos fuentes.
   - Quita duplicados y direcciones mal escritas evidentes (sin @, sin dominio).
   - Quita a quien haya pedido darse de baja: busca correos recibidos con palabras como «baja», «unsubscribe», «no quiero recibir», «eliminar» y excluye esas direcciones.

2. BORRADOR
   - Para: zoharlatinoamerica@gmail.com
   - CCO: todas las direcciones de la lista (en CCO, nunca en Para ni CC: nadie debe ver los correos de los demás).
   - Asunto: la primera línea del texto que te paso, sin la palabra «ASUNTO:».
   - Cuerpo: el resto del texto, EXACTAMENTE como viene. No cambies, resumas, traduzcas ni agregues nada. No agregues imágenes.
   - Al final del cuerpo, añade sólo esta línea: «Si no quieres recibir más este boletín, responde a este correo con la palabra BAJA.»

3. INFORME (respóndeme aquí, no por correo)
   - Cuántos suscriptores únicos encontraste (cuántos del CSV y cuántos de Gmail) y cuántos excluiste (duplicados, mal escritos, bajas).
   - Las direcciones que pidieron BAJA, para que las borre también del servidor.
   - La fecha de la suscripción más antigua y de la más reciente.
   - Si encontraste algo raro (correos de FormSubmit que no son suscripciones, avisos de activación pendiente del formulario, rebotes de envíos anteriores).
   - No me pegues la lista completa de direcciones.

Si algo no se puede hacer como está escrito, no improvises: dime qué pasó.
```
