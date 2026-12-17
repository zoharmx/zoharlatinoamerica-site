#!/usr/bin/env python3
"""
reproducir.py — Vayigash 5787, recuadro «sólo aquí» de Zohar Latinoamérica
https://zoharlatinoamerica.site/parasha/vayigash-5787/
Método: https://zoharlatinoamerica.site/metodologia/

Recalcula DESDE CERO, sin la base gran_ciclo_hebreo.db y sin bibliotecas
externas (sólo Python 3.8+ estándar), cada cifra del recuadro:

  1. En qué fecha cae Vayigash en cada uno de los 6.004 años (AM 1–6004).
  2. En qué día de la semana cae el 10 de Tevet, y en qué años en viernes.
  3. Que los otros tres ayunos fijos (3 de Tishrei, 17 de Tamuz, 9 de Av)
     nunca caen en viernes.

    python reproducir.py                          # imprime el resumen y verifica
    python reproducir.py --csv vayigash-6004-anos.csv   # además escribe el CSV

COLUMNAS de vayigash-6004-anos.csv:
  am, ciclo, posicion (1–19), bisiesto (0/1), dias_en_ano (353–355, 383–385),
  kislev_dias (29/30), vayigash_hebreo, vayigash_jdn (día juliano astronómico),
  vayigash_gregoriano (gregoriano proléptico, año astronómico: −3760 = 3761 a. e. c.),
  tevet10_jdn, tevet10_gregoriano, tevet10_dia (domingo … Shabat),
  tishrei3_dia, tamuz17_dia, av9_dia (día de la semana de la fecha del
  calendario, antes de cualquier traslado del ayuno)

Sale con código 0 si todas las cifras publicadas coinciden; 1 si alguna no.

REGLAS (las mismas del calendario hebreo fijo):
  · Molad de la Creación BeHaRaD: lunes, 5 h 204 partes. Mes de 29 d 12 h 793 p.
  · Años bisiestos: 3, 6, 8, 11, 14, 17 y 19 de cada ciclo de 19.
  · Cuatro dejiyot: Molad Zaken, GaTaRaD, BeTuTaKPaT y Lo ADU Rosh.
  · Jeshván y Kislev: 29/29 (año deficiente), 29/30 (regular), 30/30 (completo).
  · Meses fijos: Tishrei 30, Tevet 29, Shevat 30, Adar 29 (en bisiesto Adar I 30
    y Adar II 29), Nisán 30, Iyar 29, Siván 30, Tamuz 29.
REGLA DE LA PARASHÁ:
  · Bereshit se lee el primer Shabat después del 22 de Tishrei (Shemini Atzeret;
    en la diáspora el 23, Simjat Torá, que nunca cae en Shabat, así que el
    resultado es el mismo dentro y fuera de Israel).
  · De Bereshit a Vayigash ninguna parashá se une con otra: Vayigash es la
    undécima, exactamente 10 semanas (70 días) después de Bereshit; Vayeji,
    la duodécima, 7 días después de Vayigash.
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


DIAS = ["Shabat", "domingo", "lunes", "martes", "miércoles", "jueves", "viernes"]   # índice = día % 7


def anio(y):
    rh = rosh_hashana(y)
    largo = rosh_hashana(y + 1) - rh
    tipo = largo % 10                     # 3 deficiente · 4 regular · 5 completo
    jeshvan = 30 if tipo == 5 else 29
    kislev = 29 if tipo == 3 else 30
    tevet1 = rh + 30 + jeshvan + kislev   # 1 de Tevet
    adar = 30 + 29 if es_bisiesto(y) else 29
    nisan1 = tevet1 + 29 + 30 + adar      # 1 de Nisán
    tamuz1 = nisan1 + 30 + 29 + 30
    av1 = tamuz1 + 29
    bereshit = rh + 21                    # 22 de Tishrei
    bereshit += 7 - bereshit % 7 if bereshit % 7 else 7   # primer Shabat DESPUÉS
    vayigash = bereshit + 70
    d = vayigash - tevet1 + 1             # siempre en Tevet (4–11)
    assert 1 <= d <= 29
    t10 = tevet1 + 9
    return dict(am=y, ciclo=(y - 1) // 19 + 1, posicion=(y - 1) % 19 + 1,
                bisiesto=es_bisiesto(y), dias_en_ano=largo, kislev_dias=kislev,
                vayigash_hebreo=f"{d} Tevet", vayigash_jdn=vayigash + EPOCA,
                vayigash_gregoriano="%d-%02d-%02d" % gregoriano(vayigash + EPOCA),
                tevet10_jdn=t10 + EPOCA,
                tevet10_gregoriano="%d-%02d-%02d" % gregoriano(t10 + EPOCA),
                tevet10_dia=DIAS[t10 % 7],
                tishrei3_dia=DIAS[(rh + 2) % 7],
                tamuz17_dia=DIAS[(tamuz1 + 16) % 7],
                av9_dia=DIAS[(av1 + 8) % 7])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", help="una fila por año, AM 1–6004")
    args = ap.parse_args()
    filas = [anio(y) for y in range(1, 6005)]
    fallos = 0

    def chequeo(nombre, got, want):
        nonlocal fallos
        ok = got == want
        fallos += not ok
        print(f"  {'✓' if ok else '✗'} {nombre}: {got}" + ("" if ok else f"   (publicado: {want})"))

    def cuenta(clave):
        c = collections.Counter(f[clave] for f in filas)
        return {d: c[d] for d in DIAS if c[d]}

    print("Universo: AM 1–6004 = 316 ciclos de 19 años completos\n")
    print("— Control de calibración —")
    f5787 = filas[5786]
    chequeo("Vayigash 5787", (f5787["vayigash_hebreo"], f5787["vayigash_gregoriano"]), ("9 Tevet", "2026-12-19"))
    chequeo("10 de Tevet 5787", (f5787["tevet10_gregoriano"], f5787["tevet10_dia"]), ("2026-12-20", "domingo"))
    chequeo("ciclo y posición de 5787", (f5787["ciclo"], f5787["posicion"], f5787["dias_en_ano"]), (305, 11, 385))
    chequeo("total de días AM 1–6004", rosh_hashana(6005) - rosh_hashana(1), 2192942)
    chequeo("10 de Tevet 5781, 5784 y 5785 (viernes conocidos)",
            [(filas[y - 1]["tevet10_gregoriano"], filas[y - 1]["tevet10_dia"]) for y in (5781, 5784, 5785)],
            [("2020-12-25", "viernes"), ("2023-12-22", "viernes"), ("2025-01-10", "viernes")])

    print("\n— 1. Fecha de Vayigash en 6.004 años —")
    fechas = collections.Counter(f["vayigash_hebreo"] for f in filas)
    chequeo("fechas", dict(sorted(fechas.items(), key=lambda kv: int(kv[0].split()[0]))),
            {"4 Tevet": 599, "5 Tevet": 1084, "6 Tevet": 232, "7 Tevet": 1681, "9 Tevet": 1801, "11 Tevet": 607})
    vispera = [f["am"] for f in filas if f["vayigash_hebreo"] == "9 Tevet" and f["am"] >= 5787][:3]
    chequeo("Vayigash en la víspera del ayuno (9 de Tevet): próximos años", vispera, [5787, 5788, 5790])

    print("\n— 2. Día de la semana del 10 de Tevet —")
    chequeo("10 de Tevet", cuenta("tevet10_dia"),
            {"domingo": 1801, "martes": 1681, "miércoles": 232, "jueves": 1084, "viernes": 1206})
    chequeo("en Shabat / en lunes", (sum(f["tevet10_dia"] == "Shabat" for f in filas),
                                     sum(f["tevet10_dia"] == "lunes" for f in filas)), (0, 0))
    viernes = [f for f in filas if f["tevet10_dia"] == "viernes"]
    chequeo("viernes: víspera de Vayigash (11 Tevet) / de Vayeji (Vayigash el 4)",
            (sum(f["vayigash_hebreo"] == "11 Tevet" for f in viernes),
             sum(f["vayigash_hebreo"] == "4 Tevet" for f in viernes)), (607, 599))
    chequeo("viernes: los tres más recientes y los dos próximos",
            ([f["am"] for f in viernes if f["am"] < 5787][-3:], [f["am"] for f in viernes if f["am"] > 5787][:2]),
            ([5781, 5784, 5785], [5795, 5798]))
    chequeo("10 de Tevet 5795", (filas[5794]["tevet10_gregoriano"], filas[5794]["tevet10_dia"]), ("2034-12-22", "viernes"))

    print("\n— 3. Los otros tres ayunos fijos, en viernes —")
    for clave, nombre in (("tishrei3_dia", "3 de Tishrei"), ("tamuz17_dia", "17 de Tamuz"), ("av9_dia", "9 de Av")):
        print(f"     {nombre}: {cuenta(clave)}")
    chequeo("3 de Tishrei, 17 de Tamuz o 9 de Av en viernes",
            sum(f[c] == "viernes" for f in filas for c in ("tishrei3_dia", "tamuz17_dia", "av9_dia")), 0)

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(filas[0]))
            w.writeheader()
            for f in filas:
                w.writerow({**f, "bisiesto": int(f["bisiesto"])})
        print(f"\nCSV escrito: {args.csv} ({len(filas)} filas)")

    print("\nTODO COINCIDE" if not fallos else f"\n{fallos} CIFRA(S) NO COINCIDEN")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
