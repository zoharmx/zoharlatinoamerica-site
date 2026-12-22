#!/usr/bin/env python3
"""
generar_para_agente.py — convierte el paquete semanal de Facebook en el
archivo de texto plano que se le entrega al agente de Meta (Muse).

    python generar_para_agente.py "Fable 5/parasha/vayechi-5787/facebook"

Lee FACEBOOK_<slug>_<año>.md (secciones «## <Día> <n> — …», el texto en
bloques «> …», el «**PRIMER COMENTARIO:**» opcional) y la tabla
«| Día | Hora sugerida | Imagen | Formato |». Escribe PARA_EL_AGENTE_META.txt
en la misma carpeta: una ficha por publicación, sin Markdown, lista para
copiar y pegar. Sale con 1 si una sección no tiene hora o una imagen citada
no existe, o si un texto pasa de LIMITE caracteres (la herramienta del agente
de Meta admite 1.024 por texto; se cuenta en unidades UTF-16, como Facebook),
para no entregar un paquete roto.
"""
import pathlib
import re
import sys

LIMITE = 1024


def largo(t):
    return len(t.encode("utf-16-le")) // 2


carpeta = pathlib.Path(sys.argv[1])
md = next(carpeta.glob("FACEBOOK_*.md"))
texto = md.read_text(encoding="utf-8")

cabecera = texto.split("\n---\n", 1)[0]
titulo = cabecera.splitlines()[0].lstrip("# ").strip()
lineas_cab = [l.strip() for l in cabecera.splitlines()[1:4] if l.strip() and not l.startswith("**")]

# Tabla: día → (hora, imagen, formato)
tabla = {}
for fila in re.findall(r"^\|([^|\n]+)\|([^|\n]+)\|([^|\n]+)\|([^|\n]+)\|$", texto, re.M):
    dia, hora, imagen, formato = (c.strip() for c in fila)
    if dia.lower().startswith(("día", "---")):
        continue
    tabla[dia.split()[0].lower()] = (hora, imagen.strip("`"), formato)

secciones = re.split(r"^## ", texto, flags=re.M)[1:]
fichas, errores = [], []
for s in secciones:
    encabezado, cuerpo = s.split("\n", 1)
    if encabezado.lower().startswith("fuentes"):
        continue
    dia = encabezado.split()[0].lower()
    hora, imagen, formato = tabla.get(dia, ("", "", ""))
    if not hora:
        errores.append(f"sin hora en la tabla: {encabezado}")
    partes = cuerpo.split("**PRIMER COMENTARIO:**")

    def citas(bloque):
        ls = [re.sub(r"^> ?", "", l) for l in bloque.splitlines() if l.startswith(">")]
        return "\n".join(ls).strip()

    publicacion = citas(partes[0])
    comentario = citas(partes[1]) if len(partes) > 1 else ""
    nota = ""
    if "sólo si se graba" in encabezado.lower() or "sólo si se graba" in formato.lower():
        nota = "SÓLO SI TE ENTREGO EL VIDEO. Si no llega el video, no publiques nada este día."
        texto_reel = re.search(r"\*\*Texto del Reel:\*\*(.*?)(?:\*\*PRIMER|\Z)", cuerpo, re.S)
        publicacion = citas(texto_reel.group(1)) if texto_reel else publicacion
    if imagen and not imagen.startswith("(") and not (carpeta / imagen).exists():
        errores.append(f"falta la imagen {imagen}")
    for nombre, t in (("texto", publicacion), ("primer comentario", comentario)):
        if largo(t) > LIMITE:
            errores.append(f"{encabezado.strip()}: el {nombre} tiene {largo(t)} caracteres (máximo {LIMITE})")
    fichas.append((encabezado.strip(), hora, imagen, formato, nota, publicacion, comentario))

if errores:
    print("\n".join(errores), file=sys.stderr)
    sys.exit(1)

sal = [f"PUBLICACIONES DE LA SEMANA — {titulo}", *lineas_cab, "",
       "Instrucciones: publica cada ficha en el día y la hora indicados, con la imagen indicada,",
       "copiando el TEXTO exactamente. Publica el PRIMER COMENTARIO tú mismo en cuanto salga la",
       "publicación. Hora de Monterrey (UTC−6). No cambies ni resumas nada.", ""]
for n, (enc, hora, imagen, formato, nota, pub, com) in enumerate(fichas, 1):
    sal += ["=" * 70, f"PUBLICACIÓN {n}: {enc}",
            f"CUÁNDO: {enc.split('—')[0].strip()}, {hora}",
            f"IMAGEN: {imagen or '(ninguna)'}", f"FORMATO: {formato}",
            f"LARGO DEL TEXTO: {largo(pub)} caracteres"]
    if nota:
        sal.append(f"ATENCIÓN: {nota}")
    sal += ["", "TEXTO:", pub, ""]
    sal += ["PRIMER COMENTARIO:", com, ""] if com else ["PRIMER COMENTARIO: (ninguno)", ""]
sal += ["=" * 70, "Al terminar la semana, el lunes, envíame el INFORME de las instrucciones permanentes."]

destino = carpeta / "PARA_EL_AGENTE_META.txt"
destino.write_text("\n".join(sal) + "\n", encoding="utf-8-sig")
print(f"{destino}: {len(fichas)} publicaciones")
