#!/usr/bin/env python3
"""
reproducir.py — Shemot 5787, recuadro «sólo aquí» de Zohar Latinoamérica
https://zoharlatinoamerica.site/parasha/shemot-5787/
Método: https://zoharlatinoamerica.site/metodologia/

Recalcula DESDE CERO, sin la base gran_ciclo_hebreo.db y sin bibliotecas
externas (sólo Python 3.8+ estándar), cada cifra del recuadro:

  1. En qué fecha de Tevet cae Shemot en cada uno de los 6.004 años (AM 1–6004),
     y que nunca cae el 22 ni el 24: exigirían el 1 de Shevat en domingo o en
     viernes, y el 1 de Shevat no cae nunca en esos días.
  2. En cuántos años Shemot es el Shabat en que se bendice el mes de Shevat
     (Shabat Mevarjim), y en cuántos la bendición pasa a Vaerá.
  3. En cuántos años la semana siguiente, Vaerá, cae en Rosh Jódesh Shevat.
  4. Shovavim-Tat: los años bisiestos, y el molad de Shevat de 5787.

    python reproducir.py                              # imprime el resumen y verifica
    python reproducir.py --csv shemot-6004-anos.csv   # además escribe el CSV

COLUMNAS de shemot-6004-anos.csv:
  am, ciclo, posicion (1–19), bisiesto (0/1), dias_en_ano (353–355, 383–385),
  shemot_dia_tevet (18–25), shemot_jdn (día juliano astronómico),
  shemot_gregoriano (gregoriano proléptico, año astronómico: −3760 = 3761 a. e. c.),
  shevat1_dia (domingo … Shabat), shevat1_gregoriano,
  mevarjim_shevat (Shemot / Vaerá: qué parashá bendice el mes)

Sale con código 0 si todas las cifras publicadas coinciden; 1 si alguna no.

REGLAS (las mismas del calendario hebreo fijo):
  · Molad de la Creación BeHaRaD: lunes, 5 h 204 partes. Mes de 29 d 12 h 793 p.
  · Años bisiestos: 3, 6, 8, 11, 14, 17 y 19 de cada ciclo de 19.
  · Cuatro dejiyot: Molad Zaken, GaTaRaD, BeTuTaKPaT y Lo ADU Rosh.
  · Jeshván y Kislev: 29/29 (año deficiente), 29/30 (regular), 30/30 (completo).
  · Tevet tiene siempre 29 días, así que Rosh Jódesh Shevat es un solo día: el 1.
REGLA DE LA PARASHÁ:
  · Bereshit se lee el primer Shabat después del 22 de Tishrei (en la diáspora
    el 23, Simjat Torá, que nunca cae en Shabat: el resultado es el mismo).
  · De Bereshit a Shemot ninguna parashá se une con otra: Shemot, la
    decimotercera, cae exactamente 12 semanas (84 días) después de Bereshit.
  · El mes se bendice el último Shabat ANTES de Rosh Jódesh; si Rosh Jódesh cae
    en Shabat, se bendice el Shabat anterior.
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
    shevat1 = tevet1 + 29                 # Tevet: siempre 29 días
    bereshit = rh + 21                    # 22 de Tishrei
    bereshit += 7 - bereshit % 7 if bereshit % 7 else 7   # primer Shabat DESPUÉS
    shemot = bereshit + 84
    d = shemot - tevet1 + 1
    assert 1 <= d <= 29                   # Shemot, siempre en Tevet
    mev = shevat1 - 1                     # último Shabat ANTES de Rosh Jódesh
    mev -= mev % 7
    assert mev in (shemot, shemot + 7)
    return dict(am=y, ciclo=(y - 1) // 19 + 1, posicion=(y - 1) % 19 + 1,
                bisiesto=es_bisiesto(y), dias_en_ano=largo,
                shemot_dia_tevet=d, shemot_jdn=shemot + EPOCA,
                shemot_gregoriano="%d-%02d-%02d" % gregoriano(shemot + EPOCA),
                shevat1_dia=DIAS[shevat1 % 7],
                shevat1_gregoriano="%d-%02d-%02d" % gregoriano(shevat1 + EPOCA),
                mevarjim_shevat="Shemot" if mev == shemot else "Vaerá")


def molad(y, mes):
    """Molad del mes `mes` (0 = Tishrei) del año y: (día de la semana, horas, partes)
    contados desde las 18:00 de la víspera, a la manera hebrea."""
    dia, partes = divmod(BAHARAD + (meses_transcurridos(y) + mes) * MES, PPD)
    h, p = divmod(partes, PPH)
    return DIAS[dia % 7], h, p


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
    chequeo("Shemot 5787", (f["shemot_dia_tevet"], f["shemot_gregoriano"]), (23, "2027-01-02"))
    chequeo("1 de Shevat 5787", (f["shevat1_dia"], f["shevat1_gregoriano"]), ("Shabat", "2027-01-09"))
    chequeo("ciclo, posición y largo de 5787", (f["ciclo"], f["posicion"], f["dias_en_ano"]), (305, 11, 385))
    chequeo("total de días AM 1–6004", rosh_hashana(6005) - rosh_hashana(1), 2192942)

    print("\n— 1. Fecha de Shemot en 6.004 años —")
    fechas = collections.Counter(x["shemot_dia_tevet"] for x in filas)
    chequeo("día de Tevet → años", dict(sorted(fechas.items())),
            {18: 599, 19: 1084, 20: 232, 21: 1681, 23: 1801, 25: 607})
    chequeo("el 22 y el 24 de Tevet", (fechas[22], fechas[24]), (0, 0))
    dias1 = collections.Counter(x["shevat1_dia"] for x in filas)
    chequeo("1 de Shevat por día de la semana", dict(sorted(dias1.items())),
            {"Shabat": 1801, "jueves": 1206, "lunes": 1681, "martes": 232, "miércoles": 1084})
    chequeo("1 de Shevat en domingo (Shemot el 22 lo exigiría) o en viernes (el 24)",
            (dias1["domingo"], dias1["viernes"]), (0, 0))

    print("\n— 2. ¿Quién bendice el mes de Shevat? —")
    mev = collections.Counter(x["mevarjim_shevat"] for x in filas)
    chequeo("Shemot / Vaerá", (mev["Shemot"], mev["Vaerá"]), (2408, 3596))
    chequeo("Shemot bendice Shevat ⇔ cae el 23 o el 25 de Tevet",
            all((x["mevarjim_shevat"] == "Shemot") == (x["shemot_dia_tevet"] in (23, 25)) for x in filas), True)

    print("\n— 3. Vaerá en Rosh Jódesh Shevat —")
    rj = [x for x in filas if x["shevat1_dia"] == "Shabat"]
    chequeo("años con el 1 de Shevat en Shabat", len(rj), 1801)
    chequeo("son exactamente los años con Shemot el 23 de Tevet",
            {x["am"] for x in rj} == {x["am"] for x in filas if x["shemot_dia_tevet"] == 23}, True)
    chequeo("la anterior y las próximas", ([x["am"] for x in rj if x["am"] < 5787][-1:],
            [x["am"] for x in rj if x["am"] > 5787][:2]), ([5777], [5788, 5790]))

    print("\n— 4. Shovavim-Tat y el molad —")
    bis = [x for x in filas if x["bisiesto"]]
    chequeo("años bisiestos (Shovavim-Tat: ocho semanas)", len(bis), 2212)
    chequeo("bisiestos con Shemot el 23 de Tevet, como 5787", sum(x["shemot_dia_tevet"] == 23 for x in bis), 633)
    chequeo("molad de Shevat 5787 (desde las 18:00 de la víspera)", molad(5787, 4), ("viernes", 5, 995))
    dia, h, p = molad(5787, 4)
    civil = (DIAS[(DIAS.index(dia) - 1) % 7], h + 18, p // 18, p % 18) if h < 6 else (dia, h - 6, p // 18, p % 18)
    chequeo("= reloj civil (día, hora, minuto, partes), hora media de Jerusalén; Hebcal: jueves 23:55 y 5", civil,
            ("jueves", 23, 55, 5))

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
