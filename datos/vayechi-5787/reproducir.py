#!/usr/bin/env python3
"""
reproducir.py — Vayeji 5787, recuadro «sólo aquí» de Zohar Latinoamérica
https://zoharlatinoamerica.site/parasha/vayechi-5787/
Método: https://zoharlatinoamerica.site/metodologia/

Recalcula DESDE CERO, sin la base gran_ciclo_hebreo.db y sin bibliotecas
externas (sólo Python 3.8+ estándar), cada cifra del recuadro:

  1. En qué fecha de Tevet cae Vayeji en cada uno de los 6.004 años (AM 1–6004).
  2. Que nunca cae el 15 ni el 17 de Tevet, y por qué: el 17 exigiría el 10 de
     Tevet en Shabat; el 15, el 8 de Tevet en Shabat, es decir, el 10 en lunes.
  3. En cuántos años Vayeji se lee el día después del ayuno del 10 de Tevet.

    python reproducir.py                              # imprime el resumen y verifica
    python reproducir.py --csv vayeji-6004-anos.csv   # además escribe el CSV

COLUMNAS de vayeji-6004-anos.csv:
  am, ciclo, posicion (1–19), bisiesto (0/1), dias_en_ano (353–355, 383–385),
  kislev_dias (29/30), vayeji_dia_tevet (11–18), vayeji_jdn (día juliano
  astronómico), vayeji_gregoriano (gregoriano proléptico, año astronómico:
  −3760 = 3761 a. e. c.), tevet10_dia (domingo … Shabat), shemot_dia_tevet

Sale con código 0 si todas las cifras publicadas coinciden; 1 si alguna no.

REGLAS (las mismas del calendario hebreo fijo):
  · Molad de la Creación BeHaRaD: lunes, 5 h 204 partes. Mes de 29 d 12 h 793 p.
  · Años bisiestos: 3, 6, 8, 11, 14, 17 y 19 de cada ciclo de 19.
  · Cuatro dejiyot: Molad Zaken, GaTaRaD, BeTuTaKPaT y Lo ADU Rosh.
  · Jeshván y Kislev: 29/29 (año deficiente), 29/30 (regular), 30/30 (completo).
  · Tevet tiene siempre 29 días.
REGLA DE LA PARASHÁ:
  · Bereshit se lee el primer Shabat después del 22 de Tishrei (en la diáspora
    el 23, Simjat Torá, que nunca cae en Shabat: el resultado es el mismo).
  · De Bereshit a Shemot ninguna parashá se une con otra: Vayeji, la duodécima,
    cae exactamente 11 semanas (77 días) después de Bereshit; Shemot, 7 más.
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
    bereshit = rh + 21                    # 22 de Tishrei
    bereshit += 7 - bereshit % 7 if bereshit % 7 else 7   # primer Shabat DESPUÉS
    vayeji = bereshit + 77
    d = vayeji - tevet1 + 1
    assert 1 <= d <= 29 and (d + 7) <= 29  # Vayeji y Shemot, siempre en Tevet
    t10 = tevet1 + 9
    return dict(am=y, ciclo=(y - 1) // 19 + 1, posicion=(y - 1) % 19 + 1,
                bisiesto=es_bisiesto(y), dias_en_ano=largo, kislev_dias=kislev,
                vayeji_dia_tevet=d, vayeji_jdn=vayeji + EPOCA,
                vayeji_gregoriano="%d-%02d-%02d" % gregoriano(vayeji + EPOCA),
                tevet10_dia=DIAS[t10 % 7], shemot_dia_tevet=d + 7)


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

    print("Universo: AM 1–6004 = 316 ciclos de 19 años completos\n")
    print("— Control de calibración —")
    f = filas[5786]
    chequeo("Vayeji 5787", (f["vayeji_dia_tevet"], f["vayeji_gregoriano"]), (16, "2026-12-26"))
    chequeo("ciclo, posición y largo de 5787", (f["ciclo"], f["posicion"], f["dias_en_ano"]), (305, 11, 385))
    chequeo("total de días AM 1–6004", rosh_hashana(6005) - rosh_hashana(1), 2192942)

    print("\n— 1. Fecha de Vayeji en 6.004 años —")
    fechas = collections.Counter(x["vayeji_dia_tevet"] for x in filas)
    chequeo("día de Tevet → años", dict(sorted(fechas.items())),
            {11: 599, 12: 1084, 13: 232, 14: 1681, 16: 1801, 18: 607})
    chequeo("el 15 y el 17 de Tevet", (fechas[15], fechas[17]), (0, 0))
    prox = [x["am"] for x in filas if x["vayeji_dia_tevet"] == 16 and x["am"] > 5787][:2]
    chequeo("próximos años con Vayeji el 16 de Tevet", prox, [5788, 5790])

    print("\n— 2. Por qué nunca el 15 ni el 17 —")
    chequeo("10 de Tevet en Shabat (el 17 lo exigiría)", sum(x["tevet10_dia"] == "Shabat" for x in filas), 0)
    chequeo("10 de Tevet en lunes (= 8 de Tevet en Shabat; el 15 lo exigiría)",
            sum(x["tevet10_dia"] == "lunes" for x in filas), 0)

    print("\n— 3. Vayeji, el día después del ayuno —")
    despues = [x for x in filas if x["tevet10_dia"] == "viernes" and x["vayeji_dia_tevet"] == 11]
    chequeo("10 de Tevet en viernes y Vayeji el sábado 11", len(despues), 599)
    chequeo("la más reciente y la próxima", ([x["am"] for x in despues if x["am"] < 5787][-1:],
            [x["am"] for x in despues if x["am"] > 5787][:1]), ([5785], [5795]))

    print("\n— 4. Shemot, la semana siguiente —")
    chequeo("Shemot cae siempre en Tevet, del 18 al 25",
            (min(x["shemot_dia_tevet"] for x in filas), max(x["shemot_dia_tevet"] for x in filas)), (18, 25))

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(filas[0]))
            w.writeheader()
            for x in filas:
                w.writerow({**x, "bisiesto": int(x["bisiesto"])})
        print(f"\nCSV escrito: {args.csv} ({len(filas)} filas)")

    print("\nTODO COINCIDE" if not fallos else f"\n{fallos} CIFRA(S) NO COINCIDEN")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
