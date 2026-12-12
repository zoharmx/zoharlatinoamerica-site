#!/usr/bin/env python3
"""
reproducir.py — Miketz 5787, recuadro «sólo aquí» de Zohar Latinoamérica
https://zoharlatinoamerica.site/parasha/miketz-5787/
Método: https://zoharlatinoamerica.site/metodologia/

Recalcula DESDE CERO, sin la base gran_ciclo_hebreo.db y sin bibliotecas
externas (sólo Python 3.8+ estándar), cada cifra del recuadro:

  1. En qué fecha cae Miketz en cada uno de los 6.004 años (AM 1–6004).
  2. Qué día de Janucá es, y cuántos años caen fuera de Janucá.
  3. La proyección de los 7 años de abundancia y los 7 de hambre.

    python reproducir.py              # imprime el resumen y verifica las cifras
    python reproducir.py --csv miketz-6004-anos.csv --proyeccion proyeccion-yosef.csv
                                      # además escribe los dos CSV publicados

COLUMNAS de miketz-6004-anos.csv:
  am, ciclo, posicion (1–19), bisiesto (0/1), dias_en_ano (353–355, 383–385),
  kislev_dias (29/30), miketz_hebreo, miketz_jdn (día juliano astronómico),
  miketz_gregoriano (gregoriano proléptico, año astronómico: −3760 = 3761 a. e. c.),
  dia_januca (1–8; vacío = fuera de Janucá)

Sale con código 0 si todas las cifras publicadas coinciden; 1 si alguna no.

REGLAS (las mismas del calendario hebreo fijo):
  · Molad de la Creación BeHaRaD: lunes, 5 h 204 partes. Mes de 29 d 12 h 793 p.
  · Años bisiestos: 3, 6, 8, 11, 14, 17 y 19 de cada ciclo de 19.
  · Cuatro dejiyot: Molad Zaken, GaTaRaD, BeTuTaKPaT y Lo ADU Rosh.
  · Jeshván y Kislev: 29/29 (año deficiente), 29/30 (regular), 30/30 (completo).
REGLA DE LA PARASHÁ:
  · Bereshit se lee el primer Shabat después del 22 de Tishrei (Shemini Atzeret;
    en la diáspora el 23, Simjat Torá, que nunca cae en Shabat, así que el
    resultado es el mismo dentro y fuera de Israel).
  · De Bereshit a Miketz ninguna parashá se une con otra: Miketz es la décima,
    exactamente 9 semanas (63 días) después de Bereshit.
  · Janucá empieza el 25 de Kislev; día de Janucá = (fecha − 25 Kislev) + 1.
ADVERTENCIA: el calendario fijo rige desde Hillel II (siglo IV e. c.). Toda
fecha anterior es una proyección de sus reglas, no un registro histórico.
"""
import argparse
import collections
import csv
import sys

PPH = 1080                       # partes por hora
PPD = 24 * PPH                   # partes por día
MES = 29 * PPD + 12 * PPH + 793  # mes sinódico hebreo
BAHARAD = 2 * PPD + 5 * PPH + 204
ADU = {1, 4, 6}                  # día % 7: 1=dom 2=lun … 6=vie 0=Shabat
JDN_1_TISHREI_AM1 = 347998       # día juliano astronómico del 1 de Tishrei del año 1


def es_bisiesto(y):
    return ((7 * y + 1) % 19) < 7


def meses_transcurridos(y):
    return 235 * ((y - 1) // 19) + 12 * ((y - 1) % 19) + (7 * ((y - 1) % 19) + 1) // 19


def rosh_hashana(y):
    """Día ordinal (desde la época del molad) del 1 de Tishrei del año y."""
    dia, partes = divmod(BAHARAD + meses_transcurridos(y) * MES, PPD)
    if partes >= 18 * PPH:                                                    # Molad Zaken
        dia += 1
    elif dia % 7 == 3 and partes >= 9 * PPH + 204 and not es_bisiesto(y):    # GaTaRaD
        dia += 1
    elif dia % 7 == 2 and partes >= 15 * PPH + 589 and es_bisiesto(y - 1) and not es_bisiesto(y):
        dia += 1                                                              # BeTuTaKPaT
    if dia % 7 in ADU:                                                        # Lo ADU Rosh
        dia += 1
    return dia


EPOCA = JDN_1_TISHREI_AM1 - rosh_hashana(1)


def gregoriano(jdn):
    """JDN → (año, mes, día) gregoriano proléptico (año astronómico)."""
    a = jdn + 32044
    b = (4 * a + 3) // 146097
    c = a - 146097 * b // 4
    d = (4 * c + 3) // 1461
    e = c - 1461 * d // 4
    m = (5 * e + 2) // 153
    return 100 * b + d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1


def anio(y):
    rh = rosh_hashana(y)
    largo = rosh_hashana(y + 1) - rh
    tipo = largo % 10                     # 3 deficiente · 4 regular · 5 completo
    jeshvan = 30 if tipo == 5 else 29
    kislev = 29 if tipo == 3 else 30
    k25 = rh + 30 + jeshvan + 24          # 25 de Kislev
    bereshit = rh + 21                    # 22 de Tishrei
    bereshit += 7 - bereshit % 7 if bereshit % 7 else 7   # primer Shabat DESPUÉS
    miketz = bereshit + 63
    jan = miketz - k25 + 1                # día de Janucá (1–8) o >8 = fuera
    d_kislev = miketz - (rh + 30 + jeshvan) + 1
    fecha = f"{d_kislev} Kislev" if d_kislev <= kislev else f"{d_kislev - kislev} Tevet"
    return dict(am=y, ciclo=(y - 1) // 19 + 1, posicion=(y - 1) % 19 + 1,
                bisiesto=es_bisiesto(y), dias_en_ano=largo, kislev_dias=kislev,
                miketz_hebreo=fecha, miketz_jdn=miketz + EPOCA,
                miketz_gregoriano="%d-%02d-%02d" % gregoriano(miketz + EPOCA),
                dia_januca=jan if 1 <= jan <= 8 else None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", help="una fila por año, AM 1–6004")
    ap.add_argument("--proyeccion", help="los 14 años de Yosef, AM 2229–2242")
    args = ap.parse_args()
    filas = [anio(y) for y in range(1, 6005)]
    fallos = 0

    def chequeo(nombre, got, want):
        nonlocal fallos
        ok = got == want
        fallos += not ok
        print(f"  {'✓' if ok else '✗'} {nombre}: {got}" + ("" if ok else f"   (publicado: {want})"))

    print("Universo: AM 1–6004 = 316 ciclos de 19 años completos\n")
    print("— Control de calibración —")
    f5787 = filas[5786]
    chequeo("Miketz 5787", (f5787["miketz_hebreo"], f5787["miketz_gregoriano"]), ("2 Tevet", "2026-12-12"))
    chequeo("ciclo y posición de 5787", (f5787["ciclo"], f5787["posicion"], f5787["dias_en_ano"]), (305, 11, 385))
    chequeo("total de días AM 1–6004", rosh_hashana(6005) - rosh_hashana(1), 2192942)

    print("\n— 1. Fecha de Miketz en 6.004 años —")
    fechas = collections.Counter(f["miketz_hebreo"] for f in filas)
    chequeo("fechas", dict(sorted(fechas.items(), key=lambda kv: (kv[0].split()[1] != "Kislev", int(kv[0].split()[0])))),
            {"27 Kislev": 599, "28 Kislev": 1316, "30 Kislev": 1681, "2 Tevet": 1801, "4 Tevet": 607})

    print("\n— 2. Día de Janucá —")
    dias = collections.Counter(f["dia_januca"] for f in filas)
    chequeo("dentro de Janucá", sum(v for k, v in dias.items() if k), 5397)
    chequeo("fuera (todos el 4 de Tevet, Kislev de 29 días)",
            (dias[None], all(f["miketz_hebreo"] == "4 Tevet" and f["kislev_dias"] == 29
                             for f in filas if f["dia_januca"] is None)), (607, True))
    chequeo("por día de Janucá", {k: dias[k] for k in range(1, 9)},
            {1: 0, 2: 0, 3: 599, 4: 1316, 5: 0, 6: 1681, 7: 693, 8: 1108})
    octavo = [f["am"] for f in filas if f["dia_januca"] == 8 and f["am"] >= 5787][:3]
    chequeo("próximos años en el día VIII", octavo, [5787, 5788, 5791])

    print("\n— 3. Proyección: 7 años de abundancia y 7 de hambre (cronología de Rashi) —")
    print("   AM    ciclo pos  bisiesto  días")
    for f in filas[2228:2242]:
        print(f"   {f['am']}  {f['ciclo']:>4} {f['posicion']:>3}  {'sí' if f['bisiesto'] else 'no':>7}  {f['dias_en_ano']}")
    abund = rosh_hashana(2236) - rosh_hashana(2229)
    hambre = rosh_hashana(2243) - rosh_hashana(2236)
    chequeo("abundancia AM 2229–2235 (días, semanas, bisiestos)",
            (abund, abund / 7, sum(es_bisiesto(y) for y in range(2229, 2236))), (2569, 367.0, 3))
    chequeo("hambre AM 2236–2242 (días, semanas, bisiestos)",
            (hambre, hambre / 7, sum(es_bisiesto(y) for y in range(2236, 2243))), (2569, 367.0, 3))
    chequeo("posición de AM 2229", (filas[2228]["ciclo"], filas[2228]["posicion"]), (118, 6))

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(filas[0]))
            w.writeheader()
            for f in filas:
                w.writerow({**f, "bisiesto": int(f["bisiesto"]), "dia_januca": f["dia_januca"] or ""})
        print(f"\nCSV escrito: {args.csv} ({len(filas)} filas)")

    if args.proyeccion:
        with open(args.proyeccion, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["am", "tramo", "ciclo", "posicion", "bisiesto", "dias_en_ano", "dias_acumulados_en_el_tramo"])
            for tramo, rango in (("abundancia", range(2229, 2236)), ("hambre", range(2236, 2243))):
                acum = 0
                for y in rango:
                    f = filas[y - 1]
                    acum += f["dias_en_ano"]
                    w.writerow([y, tramo, f["ciclo"], f["posicion"], int(f["bisiesto"]), f["dias_en_ano"], acum])
        print(f"CSV escrito: {args.proyeccion} (14 filas)")

    print("\nTODO COINCIDE" if not fallos else f"\n{fallos} CIFRA(S) NO COINCIDEN")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
