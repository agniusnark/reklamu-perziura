#!/usr/bin/env python3
"""Reklamų CSV sumos ir užklausų skaičiai be asmens duomenų.

Įgūdis media-buyer, užduotis 103-10. Tik Python standartinė biblioteka,
jokio interneto, failus tik skaito (savitikra rašo tik į laikiną aplanką).

Režimai:
  sumos.py --antraste <failas>
      Antraštės eilutės stulpelių vardai su numeriais. Duomenų eilutės nerodo:
      jei rasta eilutė atrodo kaip duomenys (el. paštas, telefonas, data,
      skaičiai), rodo tik stulpelių skaičių ir grąžina kodą 2.
  sumos.py <failas> "<stulpelis>" [...] [--kur "<stulpelis>=<reikšmė>"]
      Kiekvienam stulpeliui duomenų eilučių skaičius, suma ir kiek langelių
      tušti ar „--“. Suvestinės eilutės (pirmas langelis „Total“, „Total: ...“,
      „Iš viso“, „Iš viso: ...“, „Suma“) į sumą neįeina: kiekvienai parodoma
      jos reikšmė ir „sutampa: taip“ arba „sutampa: ne“. Su --kur sumuojamos
      tik eilutės, kurių to stulpelio langelis lygus reikšmei (pavyzdžiui,
      --kur rezultato_tipas=Purchase), o suvestinės nelyginamos.
  sumos.py --be-rezultato <failas> "<išlaidos>" "<rezultatai>" "<rodomas>" [...]
      Eilutės, kuriose išlaidos didesnės už 0, o rezultatų 0, nuo didžiausių
      išlaidų. Suvestinės eilutės neįeina.
  sumos.py --uzklausos <failas> "<datos stulpelis>" ["<formos stulpelis>"]
           [--laikotarpis NUO IKI] ...
      Tik skaičiai: kiek eilučių kiekvieną ISO savaitę, kiekvienoje formoje ir
      kiekviename laikotarpyje (datos imtinai, formatas 2026-10-14). Data
      imama iš pirmų 10 ženklų. Kitų langelių nespausdina niekada, net klaidos
      pranešime.
  sumos.py --irankiai [--irasas <failas.jsonl>]
      Šios Claude Code sesijos įraše iškviesti MCP įrankiai, po vieną eilutę
      „- vardas“, be pasikartojimų. Įrašas yra naujausias `.jsonl` failas
      aplanke ~/.claude/projects/<šio aplanko vardas>/ (arba
      $CLAUDE_CONFIG_DIR/projects/...). Kitų aplankų įrašų neskaito niekada:
      jei šio aplanko įrašo nėra, sako „NEPATIKRINTA“ ir kodėl.
  sumos.py --ataskaita <ataskaita.md> [--meta-mcp] [--be-kampaniju] [--irasas <failas.jsonl>]
      Savaitės ataskaitos patikra: įrodymų lentelės numeriai 1, 2, 3 be
      tarpų, būsenos ir šaltiniai, sprendimų platforma („Meta“ arba
      „Google Ads“) ir verdiktai, Google verdiktai be patikrintos konversijos
      (konversijos eilutė „gerai“ tik kaip kortelės 103-10 16 punkte:
      „Ką matėm“ tik „Konversija `Primary` patvirtinta.“, šaltinyje tik
      „`context/jungtys.md` 103-16, <data>; `Primary`: savininko žodis, <data>“
      arba „`context/jungtys.md` 103-16, <data>; `Primary` iš 103-17 aprašo `<aprašo failas>`“;
      senoji numeracija 104-11 ir 104-12 irgi tinka),
      skyriaus „Sumos“ (antraštė „## Sumos“, ir su prierašu) skaičiai,
      perskaičiuoti iš šaltinyje nurodytų CSV failų (failas `...csv` arba
      „tas pats failas“, „stulpelis `<vardas>`“, neprivaloma
      „eilutė `<suvestinė>`“ ir „tipas `<rezultato tipas>`“; ankstesnio
      laikotarpio failas yra tas pats vardas su 7 dienomis ankstesnėmis
      datomis; šaltinis, minintis CSV, stulpelį ar „tas pats failas“, kurio
      perskaičiuoti nepavyksta, yra klaida, kaip ir minimi kampanijų CSV be nė
      vienos perskaičiuotos sumos), „Skirtumas“ (paskyros ar failo suma atėmus
      eilučių sumą) ir „Pokytis“ (šis laikotarpis atėmus ankstesnį arba
      procentais), kiekvienas „A ÷ B = C“ ir „A × B = C“ (perskaičiuojamas,
      C apvalinamas iki jo skaitmenų po kablelio; sprendimų lentelėje
      „A € ÷ B“ A turi būti suma eurais iš „Sumos“, tos kampanijos CSV
      eilutės, kito teisingo skaičiavimo ar antraštės, ne pirkimų ar
      paspaudimų skaičius), kiekviena data
      YYYY-MM-DD (ar tokia diena yra), rašymo įrankiai sąraše ir sesijos
      įraše (pagal vardo dalis, žr. RASYMO_ZODZIAI), el. pašto adresai ir
      Lietuvos telefono numeriai. Paskutinė eilutė „Rezultatas: tvarkoje“
      (kodas 0), „Rezultatas: taisyk“ (kodas 3) arba „Rezultatas:
      nepatikrinta“ (kodas 4: ataskaita tvarkinga, bet šio aplanko sesijos
      įrašo nerasta, todėl rašymo įrankių įraše nepatikrinta). --meta-mcp
      reikalauja bent vieno įrankio sąraše ir įraše, --be-kampaniju leidžia
      tuščią sprendimų lentelę.
  sumos.py --savitikra
      Bandymai su Google Ads ir Meta CSV ypatybėmis ir ataskaitos patikra.

Failo skaitymas: UTF-16 su BOM ar be jo, UTF-8 su BOM ar be jo, kitaip
Windows-1257. Skyriklis (kablelis, kabliataškis ar tabuliatorius) parenkamas
pagal tai, kuris duoda daugiausia vienodo ilgio eilučių. Iš skaičių nuimami
tarpai, nelaužiami tarpai, valiutos ženklai ir kodai, „%“. Kai yra ir kablelis,
ir taškas, dešimtainis yra paskutinis. Kai ženklas vienas ir po juo lygiai trys
skaitmenys, sprendžiama pagal kitus to stulpelio skaičius; jei ir jie
nepadeda, skriptas sustoja.

Išėjimo kodai: 0 gerai, 1 klaida faile ar argumentuose, 2 antraštės nėra,
3 ataskaitos patikra nepraėjo, 4 ataskaita tvarkinga, bet sesijos įrašas
nepatikrintas.
"""

import codecs
import contextlib
import csv
import datetime
import glob
import io
import json
import os
import re
import sys
import tempfile
from collections import Counter
from decimal import Decimal, InvalidOperation

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
# Lietuvos mobilieji numeriai: +370, 00370, 370 ir 8 su 6, tarpais, brūkšneliais ar skliaustais
# („(8 612) 34567“, „8 (612) 34567“). Tas pats šablonas kaip kortelių 102-01, 102-10, 103-16 ir 107 skirtuko bei
# verslo-lenta SKILL.md `grep -cE` komandose. ID su `_` priekyje („paskyra_861234567“) ir 12 skaitmenų
# ID nepažymi.
TELEFONAS = re.compile(
    r"\+370|(?<![\d_])(?:00[ -]?)?370[ -]?(?:6(?:[ -]?\d){7}|\(6\d\d\)[ -]?\d(?:[ -]?\d){4})(?!\d)"
    r"|(?<![\d+_-])(?:8[ -]?(?:6(?:[ -]?\d){7}|\(6\d\d\)[ -]?\d(?:[ -]?\d){4})|\(8[ -]?6\d\d\)[ -]?\d(?:[ -]?\d){4})(?!\d)"
)
# Spausdinant slepiamas visas numeris. TELEFONAS prasideda alternatyva „\+370“, todėl „+370 612 34567“
# jis pažymi tik iki „+370“ ir 8 skaitmenys liktų matyti. PILNAS_TELEFONAS yra tie patys numeriai su
# „+“ ar „00“ priekyje, o „+370“, po kurio numeris neatpažintas, slepiamas kartu su po jo einančiais
# skaitmenimis, tarpais, brūkšneliais ir skliaustais. TELEFONAS lieka nepakeistas: jis sutampa su
# kortelių `grep -cE` šablonu.
PILNAS_TELEFONAS = re.compile(
    r"(?<![\d_])(?:\+ ?|00[ -]?)?370[ -]?(?:6(?:[ -]?\d){7}|\(6\d\d\)[ -]?\d(?:[ -]?\d){4})(?!\d)"
    r"|(?<![\d+_-])(?:8[ -]?(?:6(?:[ -]?\d){7}|\(6\d\d\)[ -]?\d(?:[ -]?\d){4})|\(8[ -]?6\d\d\)[ -]?\d(?:[ -]?\d){4})(?!\d)"
    r"|\(?\+ ?370(?:[ ()-]*\d)*\)?"
)
DATA = re.compile(r"^\d{4}-\d{2}-\d{2}")
ILGAS_SKAICIUS = re.compile(r"^\d{5,}$")
SUVESTINE = re.compile(r"^(total|iš viso|is viso|suma)\s*(:|$)", re.I)
TUSCIA = {"", "--", "-", "—", "–", "n/a"}
VALIUTA = re.compile(r"(EUR|USD|GBP|PLN|SEK|NOK|DKK|CHF|€|\$|£|%)", re.I)
TARPAI = re.compile(r"[\s    ']")
SKAICIUS = re.compile(r"^[+-]?[\d.,]*\d[\d.,]*$")
ASMENS_STULPELIAI = ("name", "vardas", "pavard", "email", "e-mail", "el. pa", "phone", "telefon", "tel.")


class Klaida(Exception):
    def __init__(self, pranesimas, kodas=1):
        super().__init__(pranesimas)
        self.kodas = kodas


def paslepk(reiksme):
    """Langelio tekstas spausdinimui: el. paštas ir visas telefono numeris paslepiami."""
    reiksme = EMAIL.sub("<paslėpta>", reiksme)
    reiksme = PILNAS_TELEFONAS.sub("<paslėpta>", reiksme)
    return TELEFONAS.sub("<paslėpta>", reiksme)


def atrodo_asmeniska(reiksme):
    return bool(EMAIL.search(reiksme) or TELEFONAS.search(reiksme))


# ------------------------------------------------------------------ skaitymas


def dekoduok(baitai):
    if baitai.startswith(codecs.BOM_UTF16_LE) or baitai.startswith(codecs.BOM_UTF16_BE):
        return baitai.decode("utf-16")
    if baitai.startswith(codecs.BOM_UTF8):
        return baitai[len(codecs.BOM_UTF8):].decode("utf-8", errors="replace")
    if len(baitai) >= 4 and baitai[1:2] == b"\x00" and baitai[3:4] == b"\x00":
        return baitai.decode("utf-16-le", errors="replace")
    if len(baitai) >= 4 and baitai[0:1] == b"\x00" and baitai[2:3] == b"\x00":
        return baitai.decode("utf-16-be", errors="replace")
    try:
        return baitai.decode("utf-8")
    except UnicodeDecodeError:
        return baitai.decode("cp1257", errors="replace")


def parink_skyrikli(tekstas):
    eilutes = [e for e in tekstas.splitlines()[:300] if e.strip()]
    geriausias, balas = ",", (0, 0)
    for skyriklis in ("\t", ";", ","):
        ilgiai = Counter(len(r) for r in csv.reader(eilutes, delimiter=skyriklis) if len(r) > 1)
        if not ilgiai:
            continue
        laukai, kiek = max(ilgiai.items(), key=lambda kv: (kv[1], kv[0]))
        if (kiek, laukai) > balas:
            geriausias, balas = skyriklis, (kiek, laukai)
    return geriausias


def skaityk(kelias):
    try:
        with open(kelias, "rb") as f:
            baitai = f.read()
    except OSError:
        raise Klaida("Failo nepavyko atidaryti: " + os.path.basename(kelias))
    tekstas = dekoduok(baitai)
    skyriklis = parink_skyrikli(tekstas)
    eilutes = []
    for r in csv.reader(io.StringIO(tekstas, newline=""), delimiter=skyriklis):
        eilutes.append([c.replace("﻿", "").strip() for c in r])
    return eilutes


def norma(vardas):
    return re.sub(r"\s+", " ", vardas.replace("﻿", "")).strip().casefold()


def rask_stulpelius(eilutes, stulpeliai):
    """Pirma eilutė, kurioje yra visi nurodyti stulpeliai. Grąžina (eilutės nr., [indeksai])."""
    norimi = [norma(s) for s in stulpeliai]
    for i, r in enumerate(eilutes):
        turimi = [norma(c) for c in r]
        if all(n in turimi for n in norimi):
            return i, [turimi.index(n) for n in norimi]
    return None, None


def langelis_kaip_duomenys(c):
    if atrodo_asmeniska(c) or DATA.match(c) or ILGAS_SKAICIUS.match(c):
        return True
    return bool(SKAICIUS.match(TARPAI.sub("", VALIUTA.sub("", c))))


def antrastes_eilute(eilutes):
    """Antraštė be nurodytų stulpelių: pirma dažniausio ilgio eilutė su bent dviem langeliais,
    kurioje nėra nė vieno langelio, panašaus į duomenis (skaičius, data, el. paštas, telefonas).
    Grąžina (eilutės nr., eilutė, ar tikrai antraštė)."""
    ilgiai = Counter(len(r) for r in eilutes if sum(1 for c in r if c) >= 2)
    if not ilgiai:
        return None, None, False
    ilgis = max(ilgiai.items(), key=lambda kv: (kv[1], kv[0]))[0]
    pirma = None
    for i, r in enumerate(eilutes):
        if len(r) == ilgis and sum(1 for c in r if c) >= 2:
            if pirma is None:
                pirma = (i, r)
            if not any(langelis_kaip_duomenys(c) for c in r if c):
                return i, r, True
    return pirma[0], pirma[1], False


def langelis(eilute, j):
    return eilute[j] if j < len(eilute) else ""


def ar_suvestine(eilute):
    for c in eilute:
        if c:
            return bool(SUVESTINE.match(c))
    return False


def duomenu_eilutes(eilutes, nuo, stulpeliu_kiekis):
    duomenys, suvestines, praleista = [], [], 0
    for r in eilutes[nuo + 1:]:
        netusti = sum(1 for c in r if c)
        if not netusti:
            continue
        if ar_suvestine(r):
            suvestines.append(r)
        elif netusti == 1 and stulpeliu_kiekis > 2:
            praleista += 1
        else:
            duomenys.append(r)
    return duomenys, suvestines, praleista


# ------------------------------------------------------------------ skaičiai


def isvalyk_skaiciu(reiksme):
    return TARPAI.sub("", VALIUTA.sub("", reiksme))


def skyrikliu_istorija(v):
    """Ką šis skaičius pasako apie stulpelio dešimtainį ženklą: (ženklas, 'dešimtainis'|'tūkstančių') arba None."""
    if "," in v and "." in v:
        desimt = "," if v.rfind(",") > v.rfind(".") else "."
        return desimt
    for s in (",", "."):
        if v.count(s) > 1:
            return "." if s == "," else ","
        if v.count(s) == 1:
            sveika, trupmena = v.lstrip("+-").split(s)
            if len(trupmena) != 3 or sveika in ("", "0") or len(sveika) > 3:
                return s
            return None
    return None


def stulpelio_desimtainis(reiksmes):
    balsai = Counter()
    for v in reiksmes:
        d = skyrikliu_istorija(v)
        if d:
            balsai[d] += 1
    if len(balsai) == 1:
        return next(iter(balsai))
    return None


def skaicius(v, desimtainis, rodyti):
    if not SKAICIUS.match(v):
        raise Klaida("Ne skaičius: " + (paslepk(v) if rodyti else "<langelis paslėptas>"))
    if "," in v and "." in v:
        d = "," if v.rfind(",") > v.rfind(".") else "."
    elif v.count(",") > 1 or v.count(".") > 1:
        d = "." if v.count(",") > 1 else ","
    elif "," in v or "." in v:
        s = "," if "," in v else "."
        d = skyrikliu_istorija(v)
        if d is None:
            if desimtainis is None:
                raise Klaida("Neaišku, ar „" + (v if rodyti else "?") + "“ yra tūkstančiai, ar trupmena: kituose stulpelio langeliuose atsakymo nėra.")
            d = s if desimtainis == s else ("." if s == "," else ",")
    else:
        d = "."
    kitas = "." if d == "," else ","
    try:
        return Decimal(v.replace(kitas, "").replace(d, "."))
    except InvalidOperation:
        raise Klaida("Ne skaičius: " + (paslepk(v) if rodyti else "<langelis paslėptas>"))


def stulpelio_skaiciai(eiles, j, rodyti=True):
    valyti = [isvalyk_skaiciu(langelis(r, j)) for r in eiles]
    netusti = [v for v in valyti if v.casefold() not in TUSCIA]
    desimtainis = stulpelio_desimtainis(netusti)
    rezultatai = []
    for v in valyti:
        if v.casefold() in TUSCIA:
            rezultatai.append(None)
        else:
            rezultatai.append(skaicius(v, desimtainis, rodyti))
    return rezultatai


def du(x):
    return f"{x:.2f}"


# ------------------------------------------------------------------ režimai


def rezimas_antraste(kelias):
    eilutes = skaityk(kelias)
    i, r, tikra = antrastes_eilute(eilutes)
    if r is None:
        raise Klaida("Faile nerasta eilutės su bent dviem langeliais.", 2)
    if not tikra:
        print(f"Antraštės nerasta: {i + 1} eilutė atrodo kaip duomenys. Stulpelių: {len(r)}. Langelių nerodau.")
        return 2
    print(f"Antraštė: {i + 1} eilutė, stulpelių {len(r)}")
    for n, vardas in enumerate(r, 1):
        print(f"{n}. {paslepk(vardas)}")
    return 0


def nera_stulpelio(eilutes, stulpeliai, rodyti):
    tekstas = "Nerasta eilutės su visais stulpeliais: " + ", ".join("„" + s + "“" for s in stulpeliai) + "."
    if rodyti:
        i, r, tikra = antrastes_eilute(eilutes)
        if tikra:
            tekstas += " Esami stulpeliai: " + ", ".join("„" + paslepk(c) + "“" for c in r)
        else:
            tekstas += " Antraštės nerasta, paleisk --antraste."
    else:
        tekstas += " Paleisk --antraste ir patikrink vardą."
    raise Klaida(tekstas)


def skaiciuok_sumas(kelias, stulpeliai, kur=None, rodyti=True):
    """Stulpelių sumos. kur: (stulpelis, reikšmė) arba None; su juo sumuojamos tik tos duomenų
    eilutės, kurių to stulpelio langelis lygus reikšmei (be didžiųjų raidžių ir kraštinių tarpų),
    o suvestinės nelyginamos. Grąžina žodyną su antraštės eilute, kiekiais ir
    [(vardas, suma, tuščių, [(suvestinės pavadinimas, reikšmė arba None)])]."""
    eilutes = skaityk(kelias)
    norimi = list(stulpeliai) + ([kur[0]] if kur else [])
    i, idx = rask_stulpelius(eilutes, norimi)
    if i is None:
        nera_stulpelio(eilutes, norimi, rodyti)
    duomenys, suvestines, praleista = duomenu_eilutes(eilutes, i, len(eilutes[i]))
    visos = len(duomenys)
    if kur:
        j = idx[-1]
        duomenys = [r for r in duomenys if norma(langelis(r, j)) == norma(kur[1])]
        suvestines = []
    stulp = []
    for vardas, j in zip(stulpeliai, idx):
        visi = stulpelio_skaiciai(duomenys + suvestines, j, rodyti)
        reiksmes, sus = visi[:len(duomenys)], visi[len(duomenys):]
        suma = sum((x for x in reiksmes if x is not None), Decimal(0))
        tusciu = sum(1 for x in reiksmes if x is None)
        stulp.append((vardas, suma, tusciu, [(next(c for c in r if c), x) for r, x in zip(suvestines, sus)]))
    return {"antraste": i, "duomenu": len(duomenys), "visu": visos, "suvestiniu": len(suvestines),
            "praleista": praleista, "stulpeliai": stulp}


def kur_arg(tekstas):
    if "=" not in tekstas or not tekstas.split("=", 1)[0].strip():
        raise Klaida("--kur reikia „stulpelis=reikšmė“, pavyzdžiui, --kur rezultato_tipas=Purchase")
    st, rk = tekstas.split("=", 1)
    return st.strip(), rk.strip()


def rezimas_sumos(kelias, stulpeliai, kur=None):
    if not stulpeliai:
        raise Klaida("Nurodyk bent vieną stulpelį.")
    s = skaiciuok_sumas(kelias, stulpeliai, kur)
    print(f"Antraštė: {s['antraste'] + 1} eilutė; duomenų eilučių: {s['duomenu']}; suvestinės eilučių: {s['suvestiniu']}; praleista eilučių be lentelės: {s['praleista']}")
    if kur:
        print(f"Filtras: {paslepk(kur[0])} = {paslepk(kur[1])}; sumuota {s['duomenu']} iš {s['visu']} duomenų eilučių; suvestinės nelyginamos")
    for vardas, suma, tusciu, sus in s["stulpeliai"]:
        print(f"{vardas}: suma {du(suma)}; tuščių ar „--“ langelių: {tusciu}")
        for pav, x in sus:
            if x is None:
                print(f"  suvestinė „{paslepk(pav)}“: langelis tuščias")
            else:
                sutampa = "taip" if abs(x - suma) < Decimal("0.005") else "ne"
                print(f"  suvestinė „{paslepk(pav)}“: {du(x)}; sutampa: {sutampa}")
    return 0


def rezimas_be_rezultato(kelias, islaidos, rezultatai, rodomi):
    stulpeliai = [islaidos, rezultatai] + rodomi
    eilutes = skaityk(kelias)
    i, idx = rask_stulpelius(eilutes, stulpeliai)
    if i is None:
        nera_stulpelio(eilutes, stulpeliai, True)
    duomenys, _, _ = duomenu_eilutes(eilutes, i, len(eilutes[i]))
    isl = stulpelio_skaiciai(duomenys, idx[0])
    rez = stulpelio_skaiciai(duomenys, idx[1])
    rasta = []
    for r, x, y in zip(duomenys, isl, rez):
        if x is not None and x > 0 and (y is None or y == 0):
            rasta.append((x, [paslepk(langelis(r, j)) for j in idx[2:]]))
    rasta.sort(key=lambda p: p[0], reverse=True)
    viso = sum((x for x, _ in rasta), Decimal(0))
    print(f"Eilučių su išlaidomis ir be rezultato: {len(rasta)}; jų išlaidos: {du(viso)}")
    print(" | ".join([islaidos, rezultatai] + rodomi))
    for x, langeliai in rasta:
        print(" | ".join([du(x), "0"] + langeliai))
    return 0


def iso_savaite(d):
    metai, savaite, _ = d.isocalendar()
    return f"{metai}-W{savaite:02d}"


def data_is_langelio(reiksme):
    pradzia = reiksme[:10]
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", pradzia):
        return None
    try:
        return datetime.date.fromisoformat(pradzia)
    except ValueError:
        return None


def formos_galima_rodyti(vardas, reiksmes):
    v = norma(vardas)
    if any(z in v for z in ASMENS_STULPELIAI) and "form" not in v:
        return False, "stulpelio vardas rodo asmens duomenis"
    kiekiai = Counter(reiksmes)
    if any(atrodo_asmeniska(r) for r in kiekiai):
        return False, "reikšmėse yra el. paštas ar telefonas"
    if len(kiekiai) > max(10, len(reiksmes) // 2):
        return False, f"per daug skirtingų reikšmių ({len(kiekiai)})"
    if len(kiekiai) >= 3 and all(n == 1 for n in kiekiai.values()):
        return False, "kiekviena reikšmė pasikartoja tik kartą"
    return True, ""


def rezimas_uzklausos(kelias, datos, formos, laikotarpiai):
    stulpeliai = [datos] + ([formos] if formos else [])
    eilutes = skaityk(kelias)
    i, idx = rask_stulpelius(eilutes, stulpeliai)
    if i is None:
        nera_stulpelio(eilutes, stulpeliai, False)
    duomenys, _, _ = duomenu_eilutes(eilutes, i, len(eilutes[i]))
    datos_reiksmes = [data_is_langelio(langelis(r, idx[0])) for r in duomenys]
    formu = [langelis(r, idx[1]) or "(be formos)" for r in duomenys] if formos else None
    print(f"Duomenų eilučių: {len(duomenys)}; neatpažinta data: {sum(1 for d in datos_reiksmes if d is None)}")
    savaites = Counter(iso_savaite(d) for d in datos_reiksmes if d)
    print("Pagal ISO savaitę:")
    for s in sorted(savaites):
        print(f"  {s}: {savaites[s]}")
    rodyti_formas = False
    if formos:
        rodyti_formas, kodel = formos_galima_rodyti(formos, formu)
        if rodyti_formas:
            print("Pagal formą:")
            for f, n in sorted(Counter(formu).items()):
                print(f"  {paslepk(f)}: {n}")
        else:
            print(f"Formų pavadinimų nerodau: {kodel}. Patikrink, ar tai formos stulpelis.")
    for nuo, iki in laikotarpiai:
        n = [k for k, d in enumerate(datos_reiksmes) if d and nuo <= d <= iki]
        print(f"Laikotarpis nuo {nuo} iki {iki}: {len(n)}")
        if formos and rodyti_formas:
            for f, kiek in sorted(Counter(formu[k] for k in n).items()):
                print(f"  {paslepk(f)}: {kiek}")
    return 0


# ------------------------------------------------------------------ sesijos įrašas ir ataskaita

# Rašymo įrankio požymiai. Įrankio vardas (be „mcp__<serveris>__“) skaidomas į dalis
# ties „_“, „-“, „.“ ir didžiąja raide („duplicateCampaign“ yra „duplicate“ ir „campaign“).
# Tos pačios žodžių eilės yra kortelėse 102-01, 102-05, 103-06, 103-09, 103-10 ir 103-17, media-buyer
# SKILL.md ir references/meta-mcp-irankiai.md, uzduotys SKILL.md ir ad-creative
# references/rinkinio-irankiai.md: keisk visur kartu.
# RASYMO_ZODZIAI: rašymo įrankis, kur bebūtų vardo dalis („campaign_update“ irgi), ir su
# priešdėliu de, re, un, dis („deactivate“, „unpause“, „disconnect“). VEIKSMO_ZODZIAI: rašymo
# įrankis, jei prieš tą dalį vardas neturi SKAITYMO_ZODZIAI dalies („ads_set_status“ rašo,
# „get_ad_set_details“ ne).
RASYMO_ZODZIAI = ("create", "update", "delete", "remove", "edit", "modify", "activate", "enable",
                  "disable", "pause", "resume", "cancel", "archive", "restore", "publish", "boost",
                  "apply", "dismiss", "connect", "upload", "import", "add", "assign", "duplicate",
                  "copy", "clone", "send", "submit", "reply", "save", "write", "mutate", "upsert",
                  "launch", "toggle", "rename", "patch", "insert", "replace")
VEIKSMO_ZODZIAI = ("set", "end", "start", "stop", "change", "reset", "move", "mark", "schedule",
                   "execute", "batch", "post", "share", "grant", "revoke", "subscribe", "turn",
                   "link", "attach", "detach")
SKAITYMO_ZODZIAI = ("get", "list", "read", "search")
PRIESDELIAI = ("", "de", "re", "un", "dis")
PLATFORMOS = ("Meta", "Google Ads")
BUSENOS = ("gerai", "problema", "nežinoma", "netaikoma")
VERDIKTAI = ("palik", "keisk", "stabdyk", "per mažai duomenų")


def vardo_dalys(vardas):
    """Įrankio vardo dalys mažosiomis raidėmis, be „mcp__<serveris>__“ priešdėlio."""
    vardas = vardas.strip().strip("`")
    if vardas.startswith("mcp__"):
        likutis = vardas[len("mcp__"):]
        riba = likutis.find("__")
        vardas = likutis[riba + 2:] if riba >= 0 else likutis
    vardas = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", vardas)
    vardas = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", vardas)
    return [d.lower() for d in re.split(r"[^A-Za-z0-9]+", vardas) if d]


def rasymo_irankis(vardas):
    """Ar įrankio vardas rodo, kad jis ką nors keičia (žr. RASYMO_ZODZIAI ir VEIKSMO_ZODZIAI)."""
    rasymo = {p + z for z in RASYMO_ZODZIAI for p in PRIESDELIAI}
    veiksmo = {p + z for z in VEIKSMO_ZODZIAI for p in PRIESDELIAI}
    skaitymas = False
    for dalis in vardo_dalys(vardas):
        if dalis in rasymo:
            return True
        if dalis in veiksmo and not skaitymas:
            return True
        if dalis in SKAITYMO_ZODZIAI:
            skaitymas = True
    return False
SALTINIS_SU_IRODYMU = re.compile(r"ads_|get_|\.csv|jungtys\.md|playwright|browser_|Tag Assistant")
LYGIUOTE = re.compile(r"^\|\s*:?-")
SARASO_EILUTE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+(.*)$")


def rask_irasa(nurodytas=None):
    """Šios sesijos įrašo failas: naujausias .jsonl šio aplanko projekto kataloge.
    Kitų aplankų įrašų neskaito niekada: kito projekto įrašas nieko nepasako apie šią sesiją.
    Grąžina (kelias, „nurodytas“ arba „šio aplanko“) arba (None, priežastis paprastais žodžiais)."""
    if nurodytas:
        return nurodytas, "nurodytas"
    konfig = os.environ.get("CLAUDE_CONFIG_DIR")
    baze = os.path.join(konfig or os.path.join(os.path.expanduser("~"), ".claude"), "projects")
    vardas = re.sub(r"[^A-Za-z0-9]", "-", os.getcwd())
    failai = glob.glob(os.path.join(glob.escape(os.path.join(baze, vardas)), "*.jsonl"))
    if not failai:
        kur = ("$CLAUDE_CONFIG_DIR" if konfig else "~/.claude") + "/projects/" + vardas + "/"
        return None, ("šio aplanko sesijos įrašo nerasta (ieškota " + kur + "), o kitų aplankų įrašų neskaitau. "
                      "Dažniausia priežastis: Claude Code atidarytas ne asistento aplanke")
    return max(failai, key=os.path.getmtime), "šio aplanko"


def irankiu_kvietimai(kelias):
    """[(vardas, laikas)] visiems įrankių kvietimams įraše. Skaito tik pranešimų turinį, ne įrankių atsakymų tekstą."""
    kvietimai = []
    try:
        f = open(kelias, encoding="utf-8", errors="replace")
    except OSError:
        raise Klaida("Sesijos įrašo nepavyko atidaryti: " + os.path.basename(kelias))
    with f:
        for eilute in f:
            try:
                irasas = json.loads(eilute)
            except ValueError:
                continue
            zinute = irasas.get("message") if isinstance(irasas, dict) else None
            turinys = zinute.get("content") if isinstance(zinute, dict) else None
            if not isinstance(turinys, list):
                continue
            for dalis in turinys:
                if isinstance(dalis, dict) and dalis.get("type") == "tool_use" and isinstance(dalis.get("name"), str):
                    kvietimai.append((dalis["name"], str(irasas.get("timestamp", ""))))
    return kvietimai


def rezimas_irankiai(nurodytas):
    kelias, pagrindas = rask_irasa(nurodytas)
    if not kelias:
        raise Klaida("Sesijos įrašas: NEPATIKRINTA, " + pagrindas + ". Surašyk įrankius pats ir pažymėk „iš atminties, ne iš įrašo“.")
    mcp = sorted({v for v, _ in irankiu_kvietimai(kelias) if v.startswith("mcp__")})
    print(f"Įrašas: {os.path.basename(kelias)} ({pagrindas}); MCP įrankių: {len(mcp)}")
    for v in mcp:
        print("- " + v)
    return 0


def langeliai(eilute):
    return [c.strip() for c in eilute.strip().strip("|").split("|")]


# Skaičiai ataskaitoje rašomi lietuviškai: „1 234,50“, „12,44“; taškas irgi priimamas kaip dešimtainis.
LT_SKAICIUS = r"\d{1,3}(?:[   ]\d{3})+(?:,\d+)?|\d+(?:[,.]\d+)?"
VIENETAS = r"(?:\s?(?:€|EUR|Eur|eur|%|proc\.))?"
VEIKSMAS = r"\s*[÷×/*]\s*|\s+x\s+"
# „112,00 € ÷ 9 = 12,44 €“, „50 × 11,20 € = 560,00 €“, „11 × 2 × 10 € = 220,00 €“: veiksmai iš kairės į dešinę.
SKAICIAVIMAS = re.compile(r"(?<![\d,.])(?:" + LT_SKAICIUS + ")" + VIENETAS + r"(?:(?:" + VEIKSMAS + r")(?:"
                          + LT_SKAICIUS + ")" + VIENETAS + r")+\s*[=≈]\s*(?:" + LT_SKAICIUS + ")" + VIENETAS)
SKAICIAVIMO_DALIS = re.compile(r"(" + LT_SKAICIUS + r")(\s?(?:€|EUR|Eur|eur|%|proc\.))?|([÷×/*=≈])|(?<=\s)(x)(?=\s)")
PIRMAS_SKAICIUS = re.compile(r"(?<![\d,.])([-−]?)(" + LT_SKAICIUS + r")(?!\d)")
DATA_TEKSTE = re.compile(r"(?<!\d)(\d{4})-(\d{2})-(\d{2})(?!\d)")
CSV_NUORODA = re.compile(r"`([^`]+\.csv)`", re.I)
STULPELIO_NUORODA = re.compile(r"stulpel\w*\s+`([^`]+)`", re.I)
EILUTES_NUORODA = re.compile(r"eilut\w*\s+`([^`]+)`", re.I)
TIPO_NUORODA = re.compile(r"tip\w*\s+`([^`]+)`", re.I)
KUR_NUORODA = re.compile(r"kur\s+`([^`=]+)=([^`]*)`", re.I)
TAS_PATS_FAILAS = re.compile(r"\btas pats failas\b|\btame pačiame faile\b|\bto paties failo\b", re.I)
# Sumos eilutė, kurios šaltinis rodo į CSV: jei jos nepavyksta perskaičiuoti, tai klaida, ne tyla.
SUMOS_CSV_ZYME = re.compile(r"\.csv\b|stulpel|" + TAS_PATS_FAILAS.pattern, re.I)
BE_KABUCIU_TIPAS = re.compile(r"\btip(?:as|o|ą|u)\b", re.I)
BE_KABUCIU_EILUTE = re.compile(r"\beilut[eė]\b", re.I)
CSV_VARDAS = re.compile(r"[^\s`|,;()„“\"']+\.csv\b", re.I)
EURAI = re.compile(r"(?<![\d,.])(" + LT_SKAICIUS + r")\s?(?:€|EUR|Eur|eur)")
# Tik pilni 103-10 16 punkto teigiami pavidalai (ir senoji numeracija 104-11, 104-12). Formatavimo žymes leidžiam tik poromis.
PRIMARY_TEKSTAS = "Konversija `Primary` patvirtinta."
PRIMARY_PAVIDALAI = (
    "`context/jungtys.md` 103-16, <YYYY-MM-DD>; `Primary`: savininko žodis, <YYYY-MM-DD>",
    "`context/jungtys.md` 103-16, <YYYY-MM-DD>; `Primary` iš 103-17 aprašo `<relative .md path>`",
)
PRIMARY_MATEME = re.compile(r"Konversija (?:`Primary`|Primary) patvirtinta\.")
PRIMARY_DATA = r"[0-9]{4}-[0-9]{2}-[0-9]{2}"
PRIMARY_KELIAS = r"(?:[\w.-]+/)*[\w.-]+\.md"
PRIMARY_SALTINIS = re.compile(
    r"(?:`context/jungtys\.md`|context/jungtys\.md) (?:103-16|104-11), " + PRIMARY_DATA
    + r"; (?:`Primary`|Primary)(?:: savininko žodis, " + PRIMARY_DATA
    + r"| iš (?:103-17|104-12) aprašo (?:`(?P<kodas>" + PRIMARY_KELIAS + r")`|(?P<kelias>" + PRIMARY_KELIAS + r")))")
KIEKIU_STULPELIAI = frozenset(("rezultatai", "conversions", "konversijos", "paspaudimai", "clicks", "parodymai", "impressions"))
KIEKIU_EILUTES = frozenset(("meta pirkimai", "google ads užsakymai"))
VALIUTOS_ZYME = re.compile(r"€|\bEUR\b", re.I)
TIKSLUMAS = Decimal("0.005")


def lt_dec(tekstas):
    """(Decimal, skaitmenų po kablelio) iš „1 234,50“, „12,44“ ar „112.00“."""
    t = re.sub(r"[   ]", "", tekstas).replace(",", ".")
    return Decimal(t), (len(t.split(".", 1)[1]) if "." in t else 0)


def lt(x, skaitmenu=2):
    return f"{x:.{skaitmenu}f}".replace(".", ",")


def riba(skaitmenu):
    """Pusė paskutinio parašyto skaitmens vieneto: „12,44“ tinka nuo 12,435 iki 12,445."""
    return Decimal(5) * Decimal(10) ** -(skaitmenu + 1) + Decimal("1e-12")


def langelio_skaicius(tekstas):
    """Pirmas skaičius langelyje: (reikšmė su ženklu, skaitmenų po kablelio, ar ženklas parašytas,
    ar procentai) arba None, jei skaičiaus nėra."""
    m = PIRMAS_SKAICIUS.search(tekstas)
    if not m:
        return None
    v, d = lt_dec(m.group(2))
    proc = bool(re.match(r"\s?(?:%|proc\.)", tekstas[m.end():]))
    zenklas = bool(m.group(1)) or tekstas[:m.start()].rstrip().endswith("+")
    return (-v if m.group(1) else v), d, zenklas, proc


def eurais(tekstas):
    """Ar pirmas langelio skaičius yra suma eurais („130,00 €“, „130 EUR“, „€ 130“), ne pirkimų,
    paspaudimų ar procentų skaičius. Tik tokie skaičiai tinka pirmam skaičiavimo „A € ÷ B“ skaičiui."""
    m = PIRMAS_SKAICIUS.search(tekstas)
    return bool(m) and bool(re.match(r"\s*(?:€|eur)", tekstas[m.end():], re.I)
                            or re.search(r"(?:€|\beur)\s*\+?$", tekstas[:m.start()], re.I))


def platforma_is(tekstas):
    """„google“, „meta“ arba „“ pagal žodį tekste (Sumos eilutės pavadinime ar failo kelyje)."""
    t = tekstas.casefold()
    if "google" in t:
        return "google"
    if "meta" in t or "facebook" in t or "instagram" in t:
        return "meta"
    return ""


def google_konversija_patvirtinta(kas_mateme, saltinis):
    """Kortelės 103-10 16 punktas. None, jei „gerai“ pagrįstas, kitaip ko trūksta (be langelių teksto)."""
    m = PRIMARY_SALTINIS.fullmatch(saltinis.strip())
    if PRIMARY_MATEME.fullmatch(kas_mateme.strip()) and m:
        kelias = m.group("kodas") or m.group("kelias")
        if not kelias or all(dalis not in (".", "..") for dalis in kelias.split("/")):
            return None
    return ("langeliai neatitinka nustatytų pavidalų. „Ką matėm“ rašyk tik „" + PRIMARY_TEKSTAS
            + "“. „Šaltinis“ rašyk tik „" + PRIMARY_PAVIDALAI[0] + "“ arba „" + PRIMARY_PAVIDALAI[1]
            + "“. Galima rašyti su kodo kabutėmis arba be jų, o tarpus pridėti tik langelių pradžioje ir gale. "
            "Abejonė ar atšauktas patvirtinimas reiškia būseną `nežinoma`. Paaiškinimą rašyk atskiroje pastraipoje.")


def patikrink_skaiciavima(israiska):
    """Perskaičiuoja „A ÷ B = C“ ar grandinę su × ir ÷. Grąžina None, jei teisinga, kitaip teisingą C tekstu."""
    tokenai = []
    for sk, vnt, op, x in SKAICIAVIMO_DALIS.findall(israiska):
        if sk:
            v, d = lt_dec(sk)
            proc = (vnt or "").strip() in ("%", "proc.")
            tokenai.append((v / 100 if proc else v, d, proc))
        else:
            tokenai.append(op or x)
    lygu = next(k for k, t in enumerate(tokenai) if t in ("=", "≈"))
    kaire, c = tokenai[:lygu], tokenai[lygu + 1]
    rezultatas = kaire[0][0]
    for k in range(1, len(kaire), 2):
        b = kaire[k + 1][0]
        if kaire[k] in ("÷", "/"):
            if b == 0:
                return "dalyba iš nulio"
            rezultatas = rezultatas / b
        else:
            rezultatas = rezultatas * b
    c_reiksme, d, proc = c
    riba = Decimal(5) * Decimal(10) ** -(d + 1) / (100 if proc else 1) + Decimal("1e-12")
    if abs(rezultatas - c_reiksme) <= riba:
        return None
    return lt(rezultatas * (100 if proc else 1), d) + (" %" if proc else "")


def ankstesnio_failas(nuoroda):
    """Failo vardas su abiem datomis, paankstintomis 7 dienomis (ankstesnis laikotarpis pagal 8 punktą)."""
    datos = DATA_TEKSTE.findall(nuoroda)
    if len(datos) != 2:
        return None
    try:
        return DATA_TEKSTE.sub(lambda m: (datetime.date(int(m[1]), int(m[2]), int(m[3])) - datetime.timedelta(7)).isoformat(), nuoroda)
    except ValueError:
        return None


def rask_csv(nuoroda, baze):
    """CSV kelias pagal šaltinio langelį: nuo marketingas/reklamos/ (ataskaitos aplanko tėvo) arba nuo šio aplanko."""
    if os.path.isabs(nuoroda):
        kandidatai = [nuoroda]
    else:
        kandidatai = [os.path.join(baze, nuoroda), os.path.join(os.getcwd(), nuoroda),
                      os.path.join(os.getcwd(), "marketingas", "reklamos", nuoroda)]
    return next((k for k in kandidatai if os.path.isfile(k)), None)


def kampanijos_reiksmes(kelias, st_vardas, raktai):
    """Stulpelio `st_vardas` skaičiai tų CSV duomenų eilučių, kurių kuris nors langelis lygus kampanijos
    vardui ar ID. Langelių nespausdina. Tuščias sąrašas, jei failo, stulpelio ar kampanijos nėra."""
    raktai = {norma(r.strip("`")) for r in raktai if r and r.strip("`")}
    try:
        eilutes = skaityk(kelias)
    except Klaida:
        return []
    i, st_j = rask_stulpelius(eilutes, [st_vardas])
    if i is None or not raktai:
        return []
    duomenys, _, _ = duomenu_eilutes(eilutes, i, len(eilutes[i]))
    tinka = [k for k, r in enumerate(duomenys) if any(norma(c) in raktai for c in r if c)]
    reiksmes = []
    if not tinka:
        return reiksmes
    for j in st_j:  # tik skyriuje „Sumos“ nurodytas stulpelis, ne paspaudimai ar parodymai
        try:
            sk = stulpelio_skaiciai(duomenys, j, rodyti=False)
        except Klaida:
            continue
        reiksmes += [sk[k] for k in tinka if sk[k] is not None]
    return reiksmes


def tikrink_sumas(eilutes, ataskaitos_kelias, zymek, nesutampa, blogi):
    """Skyrius „Sumos“. Eilutės, kurių šaltinis yra CSV su stulpeliu, perskaičiuojamos iš failo; eilutė,
    kurios šaltinis mini CSV, stulpelį ar „tas pats failas“, bet kurios perskaičiuoti nepavyksta, yra klaida.
    „Skirtumas“ perskaičiuojamas kaip paskyros (ar failo suvestinės) suma atėmus eilučių sumą, o „Pokytis“
    kaip šis laikotarpis atėmus ankstesnį (arba procentais). Grąžina žodyną: palyginta (kiek eilučių
    perskaičiuota iš CSV), vertes {platforma: [skaičiai]} ir failai {platforma: [(kelias, stulpelis)]}
    sprendimų skaičiavimų patikrai."""
    rez = {"palyginta": 0, "vertes": {}, "failai": {}}
    if not eilutes:
        return rez
    antraste = [c.casefold() for c in eilutes[0]]
    yra_antraste = any("šaltin" in c for c in antraste)

    def stulpelis(zodis, numatytas):
        return next((k for k, c in enumerate(antraste) if zodis in c), numatytas) if yra_antraste else numatytas

    i_sal, i_sis, i_ank, i_pok = stulpelis("šaltin", 1), stulpelis("šis", 2), stulpelis("ankstesn", 3), stulpelis("pokyt", None)
    eiles = [c + [""] * 5 for c in (eilutes[1:] if yra_antraste else eilutes)]
    baze = os.path.dirname(os.path.dirname(os.path.abspath(ataskaitos_kelias)))
    atmintis = {}

    def suma(kelias, st, kur, suvestine):
        raktas = (kelias, st, kur)
        if raktas not in atmintis:
            try:
                atmintis[raktas] = skaiciuok_sumas(kelias, [st], kur, rodyti=False)["stulpeliai"][0]
            except Klaida as e:
                atmintis[raktas] = str(e)
        s = atmintis[raktas]
        if isinstance(s, str):
            return s, None
        if suvestine is None:
            return None, (s[1], None)
        rasta = [x for pav, x in s[3] if norma(pav) == norma(suvestine)]
        if not rasta:
            return "faile nėra suvestinės eilutės „" + suvestine + "“", None
        if rasta[0] is None:
            return "suvestinės „" + suvestine + "“ langelis tuščias", None
        return None, (rasta[0], abs(rasta[0] - s[1]) < TIKSLUMAS)

    def nepavyko(kas, kodel):
        zymek(nesutampa, "Šaltinio nepavyko perskaičiuoti: Sumos eilutė „" + kas + "“: " + kodel)

    # Kiekio reikšmė nesikeičia pridėjus valiutą. Prieš pildydami abu pinigų sąrašus,
    # nustatom kiekio eilutes ir stulpelius, įskaitant iš ankstesnės eilutės perimtą stulpelį.
    kiekiai = set()
    ank_failas, ank_stulpelis = None, None
    for n, c in enumerate(eiles):
        sal = c[i_sal]
        rasti = CSV_NUORODA.findall(sal)
        if rasti:
            if rasti[0] != ank_failas:
                ank_stulpelis = None
            ank_failas = rasti[0]
        naudoja_faila = bool(rasti or (ank_failas and TAS_PATS_FAILAS.search(sal)))
        st = STULPELIO_NUORODA.search(sal)
        pasirinktas = st.group(1).strip() if st else (ank_stulpelis if naudoja_faila else None)
        if naudoja_faila and st:
            ank_stulpelis = pasirinktas
        pav = c[0].strip("*_` ").casefold()
        if pav in KIEKIU_EILUTES or (pasirinktas or "").casefold() in KIEKIU_STULPELIAI:
            kiekiai.add(n)
            if any(VALIUTOS_ZYME.search(c[j]) for j in (i_sis, i_ank, i_pok) if j is not None):
                zymek(nesutampa, "Sumos eilutė „" + c[0] + "“: čia kiekis, todėl € ar EUR netinka")
        else:
            for j in (i_sis, i_ank):
                s = langelio_skaicius(c[j])
                if s and eurais(c[j]):
                    rez["vertes"].setdefault(platforma_is(c[0]), []).append(s[0])

    failas, st_vardas = None, None
    for n, c in enumerate(eiles):
        kas, sal = c[0], c[i_sal]
        rasti = CSV_NUORODA.findall(sal)
        if rasti:
            if rasti[0] != failas:
                st_vardas = None
            failas = rasti[0]
        elif not (failas and TAS_PATS_FAILAS.search(sal)):
            if SUMOS_CSV_ZYME.search(sal) and "uzklaus" not in sal.casefold():
                nepavyko(kas, "failo kelią rašyk kaip kodą nuo `marketingas/reklamos/`, pavyzdžiui, "
                         "`meta/kampanijos-<nuo>-<iki>.csv`, o „tas pats failas“ rašyk tik po eilutės su tokiu keliu")
            continue
        if "uzklaus" in failas.casefold():
            continue  # užklausų skaičius ateina iš --uzklausos, o bandomosios užklausos atimamos
        st = STULPELIO_NUORODA.search(sal)
        if st:
            st_vardas = st.group(1).strip()
        elif "stulpel" in sal.casefold():
            nepavyko(kas, "stulpelio vardą rašyk kaip kodą: „stulpelis `<vardas>`“")
            continue
        if not st_vardas:
            zymek(nesutampa, "Sumos eilutė „" + kas + "“: šaltinyje nėra stulpelio, rašyk „stulpelis `<vardas>`“")
            continue
        ei = EILUTES_NUORODA.search(sal)
        kr, tp = KUR_NUORODA.search(sal), TIPO_NUORODA.search(sal)
        if not ei and BE_KABUCIU_EILUTE.search(sal):
            nepavyko(kas, "suvestinės eilutės vardą rašyk kaip kodą: „eilutė `Total: Account`“")
            continue
        if not tp and not kr and BE_KABUCIU_TIPAS.search(sal):
            nepavyko(kas, "rezultato tipą rašyk kaip kodą: „tipas `<rezultato tipas>`“")
            continue
        suvestine = ei.group(1).strip() if ei else None
        kur = (kr.group(1).strip(), kr.group(2).strip()) if kr else (("rezultato_tipas", tp.group(1).strip()) if tp else None)
        if kur and suvestine:
            zymek(nesutampa, "Sumos eilutė „" + kas + "“: suvestinė eilutė ir tipas kartu netinka")
            continue
        rez["palyginta"] += 1
        pl = platforma_is(kas) or platforma_is(failas)
        for laikotarpis, j, nuoroda in (("šis laikotarpis", i_sis, failas), ("ankstesnis", i_ank, ankstesnio_failas(failas))):
            m = PIRMAS_SKAICIUS.search(c[j])
            ataskaitoje = (-1 if m.group(1) else 1) * lt_dec(m.group(2))[0] if m else None
            kelias = rask_csv(nuoroda, baze) if nuoroda else None
            if not kelias:
                if laikotarpis == "šis laikotarpis":
                    zymek(nesutampa, "Sumos eilutė „" + kas + "“: CSV failas nerastas: " + failas)
                elif ataskaitoje:
                    zymek(nesutampa, "Sumos eilutė „" + kas + "“, ankstesnis: " + lt(ataskaitoje) + ", bet failo "
                          + (nuoroda or "su ankstesnio laikotarpio datomis") + " nėra")
                continue
            # Kampanijos eilutės CSV faile tikrinamos tik pagal eurų stulpelį (išlaidos, pajamos), ne `rezultatai`.
            if n not in kiekiai and eurais(c[j]) and (kelias, st_vardas) not in rez["failai"].setdefault(pl, []):
                rez["failai"][pl].append((kelias, st_vardas))
            if ataskaitoje is None:
                zymek(nesutampa, "Sumos eilutė „" + kas + "“, " + laikotarpis + ": langelyje nėra skaičiaus")
                continue
            klaida, rezult = suma(kelias, st_vardas, kur, suvestine)
            if klaida:
                zymek(nesutampa, "Sumos eilutė „" + kas + "“, " + laikotarpis + ": " + klaida)
                continue
            reiksme, sutampa = rezult
            if abs(reiksme - ataskaitoje) >= TIKSLUMAS:
                zymek(nesutampa, "Suma nesutampa su CSV: „" + kas + "“, " + laikotarpis + ": ataskaitoje " + lt(ataskaitoje)
                      + ", faile " + lt(reiksme) + " (" + os.path.basename(kelias) + ", stulpelis " + st_vardas + ")")
            langelis_ = c[j].casefold()
            if suvestine and "nesutampa" in langelis_ and sutampa:
                zymek(nesutampa, "Sumos eilutė „" + kas + "“, " + laikotarpis + ": parašyta „nesutampa“, o eilučių suma sutampa su suvestine")
            elif suvestine and "sutampa" in langelis_ and "nesutampa" not in langelis_ and sutampa is False:
                zymek(nesutampa, "Sumos eilutė „" + kas + "“, " + laikotarpis + ": parašyta „sutampa“, o eilučių suma su suvestine nesutampa")

    # „Skirtumas“: artimiausia aukščiau esanti eilučių sumos eilutė (B) ir tos pačios platformos paskyros
    # ar failo suvestinės eilutė (A); skirtumas yra A atėmus B. Be ženklo parašytas skirtumas lyginamas be ženklo.
    def kas_(n):
        return eiles[n][0].casefold()

    for k, c in enumerate(eiles):
        kas = c[0]
        if not re.search(r"(?<!\w)skirtumas(?!\w)", kas, re.I):
            continue  # „Skirtumas“, „**Skirtumas**“, „Google skirtumas“; „Skirtumo priežastis“ ne skaičius
        b = next((n for n in range(k - 1, -1, -1) if "eilu" in kas_(n) and "skirtum" not in kas_(n)), None)
        pl = platforma_is(eiles[b][0]) if b is not None else ""
        a = next((n for n in range(k - 1, -1, -1) if n != b and "skirtum" not in kas_(n)
                  and re.search(r"paskyr|failo sum|suvestin", kas_(n)) and platforma_is(eiles[n][0]) in (pl, "")), None)
        for laikotarpis, j in (("šis laikotarpis", i_sis), ("ankstesnis", i_ank)):
            v = langelio_skaicius(c[j])
            av = langelio_skaicius(eiles[a][j]) if a is not None else None
            bv = langelio_skaicius(eiles[b][j]) if b is not None else None
            if v is None:
                if av and bv and laikotarpis == "šis laikotarpis":
                    zymek(blogi, "Skirtumo langelyje nėra skaičiaus: Sumos eilutė „" + kas + "“, " + laikotarpis
                          + ", turi būti " + lt(av[0] - bv[0]))
                continue
            if av is None or bv is None:
                zymek(blogi, "Skirtumo nepavyko perskaičiuoti: Sumos eilutė „" + kas + "“, " + laikotarpis
                      + ". Virš jos turi būti paskyros (ar failo) sumos ir eilučių sumos eilutės su skaičiais")
                continue
            tiketina = av[0] - bv[0]
            if abs((v[0] if v[2] else abs(v[0])) - (tiketina if v[2] else abs(tiketina))) > riba(v[1]):
                zymek(blogi, "Skirtumas neteisingas: Sumos eilutė „" + kas + "“, " + laikotarpis
                      + ": paskyros suma atėmus eilučių sumą yra " + lt(tiketina))

    # „Pokytis“: šis laikotarpis atėmus ankstesnį, o su „%“ santykinis pokytis (rodikliui procentais
    # tinka ir procentiniai punktai).
    if i_pok is not None:
        for c in eiles:
            kas = c[0]
            p = langelio_skaicius(c[i_pok])
            if p is None:
                continue
            s, a = langelio_skaicius(c[i_sis]), langelio_skaicius(c[i_ank])
            if s is None or a is None:
                zymek(blogi, "Pokyčio nepavyko perskaičiuoti: Sumos eilutė „" + kas + "“: šiame ar ankstesniame laikotarpyje nėra skaičiaus")
                continue
            galimi = [s[0] - a[0]] if (not p[3] or s[3]) else []
            if p[3] and a[0]:
                galimi.append((s[0] - a[0]) / a[0] * 100)
            if not galimi:
                zymek(blogi, "Pokytis neteisingas: Sumos eilutė „" + kas + "“: pokytis procentais, o ankstesnis laikotarpis 0")
                continue
            if not any(abs(p[0] - g) <= riba(p[1]) for g in galimi):
                zymek(blogi, "Pokytis neteisingas: Sumos eilutė „" + kas + "“: šis laikotarpis atėmus ankstesnį yra "
                      + lt(galimi[-1] if p[3] else galimi[0]) + (" %" if p[3] else ""))
    return rez


def tikrink_sprendimu_skaiciavimus(sprendimai, sumu, isvestos, antrastes_eurai, zymek, blogi):
    """Sprendimų lentelėje kiekvienas „A € ÷ B = C“ ar „A ÷ B = C €“ (kaina už rezultatą, ROAS) turi pradėti
    nuo sumos eurais, kurią ataskaita jau pagrindė: skyriaus „Sumos“ tos platformos sumos su €, tos kampanijos
    eilutės CSV faile (pagal vardą ar ID, tik skyriuje „Sumos“ nurodytame eurų stulpelyje), kito teisingo
    skaičiavimo rezultato eurais ar antraštės sumos eurais (tikslinė kaina, marža). Pirkimų ar paspaudimų
    skaičius netinka."""
    eurai = ("€", "EUR", "Eur", "eur")
    for n, c in enumerate(sprendimai, 1):
        pl = {"Meta": "meta", "Google Ads": "google"}.get(c[1].strip("`").strip())
        tekstas = " | ".join(c[:6])
        for m in SKAICIAVIMAS.finditer(tekstas):
            dalys = SKAICIAVIMO_DALIS.findall(m.group(0))
            # Kaina už rezultatą ar ROAS: „A € ÷ B = C“ arba „A ÷ B = C €“. „9 ÷ 210 = 4,29 %“ netikrinamas.
            if len(dalys) < 3 or not dalys[0][0] or dalys[1][2] not in ("÷", "/") \
                    or not ((dalys[0][1] or "").strip() in eurai or (dalys[-1][1] or "").strip() in eurai):
                continue
            a, d = lt_dec(dalys[0][0])
            if pl:
                zinomos = sumu["vertes"].get(pl, []) + sumu["vertes"].get("", [])
                failai = sumu["failai"].get(pl, [])
            else:
                zinomos = [v for vs in sumu["vertes"].values() for v in vs]
                failai = [f for fs in sumu["failai"].values() for f in fs]
            for kelias, st in failai:
                zinomos = zinomos + kampanijos_reiksmes(kelias, st, [c[0], c[2]])
            zinomos = zinomos + [v for t, v in isvestos if t != m.group(0)] + antrastes_eurai
            if not any(abs(a - v) <= riba(d) for v in zinomos):
                zymek(blogi, "Pirmas skaičius ne iš skyriaus „Sumos“: „" + m.group(0).strip() + "“, sprendimų eilutė " + str(n)
                      + ". Išlaidas ar pajamas imk iš skyriaus „Sumos“ arba iš tos kampanijos eilutės CSV faile, "
                      "o skyriuje „Sumos“ sumas eurais rašyk su €")


def rezimas_ataskaita(kelias, meta_mcp, be_kampaniju, irasas):
    try:
        with open(kelias, encoding="utf-8-sig") as f:
            tekstas = f.read()
    except (OSError, UnicodeDecodeError):
        raise Klaida("Ataskaitos nepavyko perskaityti: " + os.path.basename(kelias))
    skyrius = ""
    irodymai, sprendimai, irankiai, sumu_eilutes, be_kodo = [], [], [], [], []
    kode = False
    for eilute in tekstas.splitlines():
        if eilute.lstrip().startswith(("```", "~~~")):
            kode = not kode
            continue
        if kode:
            continue
        be_kodo.append(eilute)
        if eilute.startswith("## "):
            skyrius = eilute
            continue
        lenteles_eilute = eilute.strip().startswith("|") and not LYGIUOTE.match(eilute.strip())
        if "Įrodymų lentelė" in skyrius and lenteles_eilute:
            c = langeliai(eilute) + [""] * 5
            if not re.match(r"^Nr\.?$", c[0]):
                irodymai.append(c)
        elif "Sprendimai" in skyrius and lenteles_eilute:
            c = langeliai(eilute) + [""] * 6
            if c[0] != "Kampanija":
                sprendimai.append(c)
        elif re.match(r"^##\s+Sumos\b", skyrius) and lenteles_eilute:
            sumu_eilutes.append(langeliai(eilute))
        elif "Iškviesti įrankiai" in skyrius:
            m = SARASO_EILUTE.match(eilute)
            if m:
                irankiai.append(m.group(1).strip().strip("`"))

    def zymek(sarasas, tekstas):
        sarasas.append(tekstas)
        print(paslepk(tekstas))

    nr, seka, bus, sal, irod, be_primary = [], [], [], [], [], []
    google_eilute, google_patikrinta = False, False
    for n, c in enumerate(irodymai, 1):
        m = re.match(r"^(\d+)\.?$", c[0])
        if not m:
            zymek(nr, "Netinkamas Nr.: " + c[0])
        elif int(m.group(1)) != n:
            zymek(seka, "Nr. ne iš eilės: " + c[0] + ", turi būti " + str(n))
        if c[2] not in BUSENOS:
            zymek(bus, "Netinkama būsena, eilutė " + c[0])
        if not c[4]:
            zymek(sal, "Nėra šaltinio, eilutė " + c[0])
        elif c[2] in ("gerai", "problema") and not SALTINIS_SU_IRODYMU.search(c[4]):
            zymek(irod, "Šaltinis be įrankio ar failo, eilutė " + c[0])
        if "Google Ads konversija" in c[1]:
            google_eilute = True
            if c[2] == "gerai":
                trukumas = google_konversija_patvirtinta(c[3], c[4])
                if trukumas is None:
                    google_patikrinta = True
                else:
                    zymek(be_primary, "Google konversija „gerai“, bet " + trukumas + ", eilutė " + c[0])
    be_verd, google_verd, be_platformos = [], [], []
    for c in sprendimai:
        platforma = c[1].strip("`").strip()
        if platforma not in PLATFORMOS:
            zymek(be_platformos, "Netinkama platforma: " + c[0] + " („" + platforma + "“, reikia " + " arba ".join(PLATFORMOS) + ")")
        if c[3] not in VERDIKTAI:
            zymek(be_verd, "Be verdikto: " + c[0])
        if platforma == "Google Ads" and not google_patikrinta and c[3] == "stabdyk":
            zymek(google_verd, "Google verdiktas be patikrintos konversijos: " + c[0])

    sumu_klaidos, skaiciavimai, blogi_skaiciavimai, isvestos = [], 0, [], []
    sumu = tikrink_sumas(sumu_eilutes, kelias, zymek, sumu_klaidos, blogi_skaiciavimai)
    sumu_palyginta = sumu["palyginta"]
    for e in be_kodo:
        ribos = []
        for m in SKAICIAVIMAS.finditer(e):
            skaiciavimai += 1
            ribos.append(m.span())
            teisingai = patikrink_skaiciavima(m.group(0))
            if teisingai:
                zymek(blogi_skaiciavimai, "Skaičiavimas neteisingas: „" + m.group(0).strip() + "“, turi būti " + teisingai)
            else:
                rezultatas = langelio_skaicius(re.split(r"[=≈]", m.group(0))[-1])
                # Kitam „A € ÷ B“ tinka tik rezultatas eurais: „50 × 11,20 € = 560,00 €“, ne „100 × 2 = 200“ ar „… = 4,29 %“.
                if rezultatas and not rezultatas[3] and re.search(r"€|\beur", m.group(0), re.I):
                    isvestos.append((m.group(0), rezultatas[0]))
        for m in re.finditer(r"[÷×]", e):
            if not any(a <= m.start() < b for a, b in ribos):
                istrauka = e[max(0, m.start() - 25):m.end() + 25].strip(" |")
                zymek(blogi_skaiciavimai, "Skaičiavimas be „= rezultato“, rašyk „A ÷ B = C“: „" + istrauka + "“")
    antraste_iki = next((k for k, e in enumerate(be_kodo) if e.startswith("## ")), len(be_kodo))
    antrastes_eurai = [lt_dec(m.group(1))[0] for e in be_kodo[:antraste_iki] for m in EURAI.finditer(e)]
    tikrink_sprendimu_skaiciavimus(sprendimai, sumu, isvestos, antrastes_eurai, zymek, blogi_skaiciavimai)
    csv_failai = [f for e in be_kodo for f in CSV_VARDAS.findall(e) if "uzklaus" not in f.casefold()]
    netikros_datos = []
    for m in DATA_TEKSTE.finditer(tekstas):
        try:
            datetime.date(int(m[1]), int(m[2]), int(m[3]))
        except ValueError:
            if m.group(0) not in netikros_datos:
                netikros_datos.append(m.group(0))
                print("Netikra data: " + m.group(0))

    rasymo_sarase = []
    for v in irankiai:
        if rasymo_irankis(v):
            zymek(rasymo_sarase, "Rašymo įrankis sąraše: " + v)
    el_pastu = sum(1 for e in tekstas.splitlines() if EMAIL.search(e))
    telefonu = sum(1 for e in tekstas.splitlines() if TELEFONAS.search(e))

    klaidos = []
    if not irodymai:
        klaidos.append("KLAIDA: įrodymų lentelėje nėra eilučių")
    if not sprendimai and not be_kampaniju:
        klaidos.append("KLAIDA: sprendimų lentelė tuščia")
    if meta_mcp and not irankiai:
        klaidos.append("KLAIDA: įrankių sąrašas tuščias, nors Meta skaityta per MCP")
    if csv_failai and not sumu_palyginta:
        klaidos.append("KLAIDA: ataskaitoje minimi kampanijų CSV failai, bet skyriuje „Sumos“ nė viena suma neperskaičiuota iš CSV. "
                       "Šaltinyje rašyk failo kelią kaip kodą ir „stulpelis `<vardas>`“")
    irasas, pagrindas = rask_irasa(irasas)
    rasymo_irase, nepatikrinta = [], ""
    if not irasas:
        nepatikrinta = pagrindas
        iraso_eilute = "Sesijos įrašas: nerastas"
    else:
        kvietimai = [(v, laikas) for v, laikas in irankiu_kvietimai(irasas) if v.startswith("mcp__")]
        for v, laikas in kvietimai:
            if rasymo_irankis(v):
                zymek(rasymo_irase, "Rašymo įrankis įraše: " + v + (", " + laikas if laikas else ""))
        if meta_mcp and not kvietimai:
            klaidos.append("KLAIDA: sesijos įraše nėra MCP įrankių, nors Meta skaityta per MCP")
        iraso_eilute = f"Sesijos įrašas: {os.path.basename(irasas)} ({pagrindas}); MCP kvietimų: {len(kvietimai)}"

    print("Įrodymų eilučių: " + str(len(irodymai)))
    print("Netinkamas Nr.: " + str(len(nr)))
    print("Nr. ne iš eilės: " + str(len(seka)))
    print("Be tinkamos būsenos: " + str(len(bus)))
    print("Be šaltinio: " + str(len(sal)))
    print("Gerai ar problema be įrankio ar failo: " + str(len(irod)))
    print("Google konversijos eilutė: " + ("gerai" if google_patikrinta else ("gerai be Primary" if be_primary else ("ne gerai" if google_eilute else "nėra"))))
    print("Sprendimų: " + str(len(sprendimai)))
    print("Sprendimų su netinkama platforma: " + str(len(be_platformos)))
    print("Sprendimų be verdikto: " + str(len(be_verd)))
    print("Google verdiktų be patikrintos konversijos: " + str(len(google_verd)))
    print("Sumų eilučių, perskaičiuotų iš CSV: " + str(sumu_palyginta))
    print("Sumų, nesutampančių su CSV: " + str(len(sumu_klaidos)))
    print("Skaičiavimų (÷, ×): " + str(skaiciavimai))
    print("Neteisingų skaičiavimų: " + str(len(blogi_skaiciavimai)))
    print("Netikrų datų: " + str(len(netikros_datos)))
    print("Įrankių sąraše: " + str(len(irankiai)))
    print("Rašymo įrankių sąraše: " + str(len(rasymo_sarase)))
    print(iraso_eilute)
    print("Rašymo įrankių įraše: " + ("NEPATIKRINTA, " + nepatikrinta if nepatikrinta else str(len(rasymo_irase))))
    print("Eilučių su el. pašto adresu: " + str(el_pastu))
    print("Eilučių su telefono numeriu: " + str(telefonu))
    for k in klaidos:
        print(k)
    taisyti = (nr or seka or bus or sal or irod or be_primary or be_platformos or be_verd or google_verd or sumu_klaidos
               or blogi_skaiciavimai or netikros_datos or rasymo_sarase or rasymo_irase or el_pastu or telefonu or klaidos)
    if taisyti:
        print("Rezultatas: taisyk")
        return 3
    if nepatikrinta:
        print("Rezultatas: nepatikrinta")
        return 4
    print("Rezultatas: tvarkoje")
    return 0


# ------------------------------------------------------------------ argumentai


def data_arg(tekstas):
    try:
        return datetime.date.fromisoformat(tekstas)
    except ValueError:
        raise Klaida("Netinkama data: " + tekstas + " (reikia 2026-10-14)")


def vykdyk(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 1
    if argv[0] == "--savitikra":
        return savitikra()
    if argv[0] == "--antraste":
        if len(argv) != 2:
            raise Klaida("Naudojimas: sumos.py --antraste <failas>")
        return rezimas_antraste(argv[1])
    if argv[0] == "--be-rezultato":
        if len(argv) < 5:
            raise Klaida("Naudojimas: sumos.py --be-rezultato <failas> <išlaidos> <rezultatai> <rodomas> ...")
        return rezimas_be_rezultato(argv[1], argv[2], argv[3], argv[4:])
    if argv[0] == "--uzklausos":
        likusieji, laikotarpiai = [], []
        k = 1
        while k < len(argv):
            if argv[k] == "--laikotarpis":
                if k + 2 >= len(argv):
                    raise Klaida("--laikotarpis reikia dviejų datų: NUO IKI")
                nuo, iki = data_arg(argv[k + 1]), data_arg(argv[k + 2])
                laikotarpiai.append((nuo, iki))
                k += 3
            else:
                likusieji.append(argv[k])
                k += 1
        if len(likusieji) not in (2, 3):
            raise Klaida("Naudojimas: sumos.py --uzklausos <failas> <datos stulpelis> [<formos stulpelis>] [--laikotarpis NUO IKI]")
        return rezimas_uzklausos(likusieji[0], likusieji[1], likusieji[2] if len(likusieji) == 3 else None, laikotarpiai)
    if argv[0] in ("--irankiai", "--ataskaita"):
        likusieji, zymes, irasas = [], set(), None
        k = 1
        while k < len(argv):
            if argv[k] == "--irasas":
                if k + 1 >= len(argv):
                    raise Klaida("--irasas reikia failo")
                irasas = argv[k + 1]
                k += 2
            elif argv[k] in ("--meta-mcp", "--be-kampaniju") and argv[0] == "--ataskaita":
                zymes.add(argv[k])
                k += 1
            else:
                likusieji.append(argv[k])
                k += 1
        if argv[0] == "--irankiai":
            if likusieji:
                raise Klaida("Naudojimas: sumos.py --irankiai [--irasas <failas.jsonl>]")
            return rezimas_irankiai(irasas)
        if len(likusieji) != 1:
            raise Klaida("Naudojimas: sumos.py --ataskaita <ataskaita.md> [--meta-mcp] [--be-kampaniju] [--irasas <failas.jsonl>]")
        return rezimas_ataskaita(likusieji[0], "--meta-mcp" in zymes, "--be-kampaniju" in zymes, irasas)
    if argv[0].startswith("--"):
        raise Klaida("Nežinomas režimas: " + argv[0])
    stulpeliai, kur = [], None
    k = 1
    while k < len(argv):
        if argv[k] == "--kur":
            if k + 1 >= len(argv) or kur:
                raise Klaida("Naudojimas: sumos.py <failas> <stulpelis> ... [--kur <stulpelis>=<reikšmė>], --kur tik vieną kartą")
            kur = kur_arg(argv[k + 1])
            k += 2
        else:
            stulpeliai.append(argv[k])
            k += 1
    return rezimas_sumos(argv[0], stulpeliai, kur)


def main(argv):
    try:
        return vykdyk(argv)
    except Klaida as e:
        print("KLAIDA: " + str(e))
        return e.kodas
    except IndexError:
        print("KLAIDA: trūksta argumentų. Paleisk --help.")
        return 1


# ------------------------------------------------------------------ savitikra


def paleisk(argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        kodas = main(argv)
    return kodas, buf.getvalue()


def savitikra():
    atvejai = []

    def tikrink(pavadinimas, argv, kodas, yra=(), nera=()):
        gautas, isvestis = paleisk(argv)
        gerai = gautas == kodas and all(s in isvestis for s in yra) and not any(s in isvestis for s in nera)
        atvejai.append((pavadinimas, gerai, gautas, isvestis))

    with tempfile.TemporaryDirectory() as d:
        def failas(vardas, tekstas, koduote="utf-8", bom=b""):
            kelias = os.path.join(d, vardas)
            with open(kelias, "wb") as f:
                f.write(bom + tekstas.encode(koduote))
            return kelias

        # 1. Kortelės pavyzdys: pavadinimo ir datų eilutės virš antraštės, tūkstančių kablelis, „--“, suvestinė.
        k1 = failas("google.csv", 'Campaign report\nOctober 2026\nCampaign,Cost,Conversions\nA,"1,234.50",2\nB,--,0\nC,10.00,1\nTotal: Account,"1,244.50",3\n')
        tikrink("Google CSV su pavadinimo eilutėmis", [k1, "Cost", "Conversions"], 0,
                ["Antraštė: 3 eilutė; duomenų eilučių: 3; suvestinės eilučių: 1", "Cost: suma 1244.50; tuščių ar „--“ langelių: 1",
                 "suvestinė „Total: Account“: 1244.50; sutampa: taip", "Conversions: suma 3.00", "suvestinė „Total: Account“: 3.00; sutampa: taip"])
        tikrink("Stulpelio vardas be didžiųjų raidžių", [k1, "cost"], 0, ["cost: suma 1244.50"])

        # 2. Datų eilutė su kableliais be kabučių virš antraštės.
        k2 = failas("datos.csv", "Campaign report\nOctober 1, 2026 - October 7, 2026\nCampaign,Cost,Clicks\nA,5.50,3\nB,4.50,2\nTotal: Campaigns,10.00,5\n")
        tikrink("Datų eilutė su kableliais", [k2, "Cost", "Clicks"], 0, ["Cost: suma 10.00", "Clicks: suma 5.00", "sutampa: taip"], ["sutampa: ne"])
        tikrink("Antraštė po datų eilute", ["--antraste", k2], 0, ["Antraštė: 3 eilutė, stulpelių 3", "1. Campaign", "2. Cost"])

        # 3. UTF-16 su BOM, tabuliatorius, Google eksportas su keliomis suvestinėmis.
        k3 = failas("utf16.csv", "Campaign report\nOctober 2026\nCampaign\tCost\tConversions\nA\t1,234.50\t2.00\nB\t10.00\t0.00\nTotal: Account\t1,244.50\t2.00\nTotal: Search\t1,234.50\t2.00\n", "utf-16-le", codecs.BOM_UTF16_LE)
        tikrink("UTF-16 su BOM ir tabuliatoriais", [k3, "Cost", "Conversions"], 0,
                ["Cost: suma 1244.50", "suvestinė „Total: Account“: 1244.50; sutampa: taip", "suvestinė „Total: Search“: 1234.50; sutampa: ne", "Conversions: suma 2.00"])
        k3b = failas("utf16be.csv", "Campaign\tCost\nA\t1.50\nB\t2.50\n", "utf-16-be")
        tikrink("UTF-16 be BOM", [k3b, "Cost"], 0, ["Cost: suma 4.00"])

        # 4. UTF-8 su BOM, kabliataškis, dešimtainis kablelis, tarpai ir nelaužiami tarpai, euro ženklas.
        k4 = failas("lt.csv", "Kampanija;Išlaidos;Konversijos\nRuduo;1 234,50 €;2\nŽiema;€ 10,00;1\nPavasaris;0,5 EUR;0\nIš viso: paskyra;1 245,00 €;3\n", "utf-8", codecs.BOM_UTF8)
        tikrink("Kabliataškis, kablelis, euro ženklas, BOM", [k4, "Išlaidos", "Konversijos"], 0,
                ["Išlaidos: suma 1245.00", "suvestinė „Iš viso: paskyra“: 1245.00; sutampa: taip", "Konversijos: suma 3.00"])

        # 5. Windows-1257 koduotė.
        k5 = failas("cp1257.csv", "Kampanija;Išlaidos\nŠventės;12,30\nŽiema;7,70\n", "cp1257")
        tikrink("Windows-1257", [k5, "Išlaidos"], 0, ["Išlaidos: suma 20.00"])

        # 6. Trys skaitmenys po vienintelio ženklo.
        k6 = failas("dviprasmis.csv", "Campaign,Cost\nA,\"1,234\"\nB,\"10,50\"\n")
        tikrink("1,234 šalia 10,50 yra trupmena", [k6, "Cost"], 0, ["Cost: suma 11.73"])
        k7 = failas("tukst.csv", "Campaign,Cost\nA,\"1,234\"\nB,\"2,000.25\"\n")
        tikrink("1,234 šalia 2,000.25 yra tūkstančiai", [k7, "Cost"], 0, ["Cost: suma 3234.25"])
        k8 = failas("neaisku.csv", "Campaign,Cost\nA,\"1,234\"\nB,\"2,500\"\n")
        tikrink("Neaiškus skaičius sustabdo", [k8, "Cost"], 1, ["KLAIDA: Neaišku"])
        k9 = failas("daug.csv", "Kampanija;Išlaidos\nA;1.234.567,89\nB;0,11\n")
        tikrink("Keli tūkstančių taškai 1.234.567,89", [k9, "Išlaidos"], 0, ["Išlaidos: suma 1234568.00"])
        k10 = failas("proc.csv", "Campaign,CTR,Cost\nA,12.5%,USD 3.00\nB,7.5 %,2.00 USD\n")
        tikrink("Procentai ir valiutos kodas", [k10, "CTR", "Cost"], 0, ["CTR: suma 20.00", "Cost: suma 5.00"])

        # 7. Nėra stulpelio.
        tikrink("Nėra stulpelio", [k1, "Kaina"], 1, ["KLAIDA", "Esami stulpeliai: „Campaign“, „Cost“, „Conversions“"])
        tikrink("Ne skaičius", [k1, "Campaign"], 1, ["KLAIDA: Ne skaičius"])

        # 8. Paieškos terminai be rezultato.
        k11 = failas("terminai.csv", "Search terms report\nOctober 2026\nSearch term,Campaign,Ad group,Clicks,Cost,Conversions\nnemokamai,A,G1,4,12.00,0.00\nkaina vilnius,A,G1,3,5.00,1.00\ndarbas,A,G2,2,20.00,--\nnulis,A,G2,0,0.00,0.00\nTotal: Search terms,,,9,37.00,1.00\n")
        kodas, isv = paleisk(["--be-rezultato", k11, "Cost", "Conversions", "Search term", "Campaign", "Ad group", "Clicks"])
        eiles = [e for e in isv.splitlines() if e[:1].isdigit()]
        atvejai.append(("Be rezultato, nuo didžiausių išlaidų", kodas == 0 and "Eilučių su išlaidomis ir be rezultato: 2; jų išlaidos: 32.00" in isv
                        and len(eiles) == 2 and eiles[0].startswith("20.00") and "darbas" in eiles[0] and "nemokamai" in eiles[1]
                        and "kaina vilnius" not in isv and "nulis" not in isv and "Total" not in isv, kodas, isv))

        # 9. Užklausos: tik skaičiai, jokių asmens duomenų.
        uzk = ("id,created_time,form_name,full_name,email,phone_number\n"
               "1001,2026-10-13T10:00:00+0300,Konsultacija,Jonas Jonaitis,jonas@pavyzdys.lt,+37061234567\n"
               "1002,2026-10-14T11:00:00+0300,Konsultacija,Ona Onaitė,ona@pavyzdys.lt,861234567\n"
               "1003,2026-10-19T09:00:00+0300,Kaina,Petras Petraitis,petras@pavyzdys.lt,8 612 34567\n"
               "1004,14/10/2026,Kaina,Asta Astaitė,asta@pavyzdys.lt,+370 612 34567\n")
        k12 = failas("uzklausos.csv", uzk, "utf-8", codecs.BOM_UTF8)
        asmens = ["Jonas", "Ona", "Petras", "Asta", "@", "612", "Jonaitis"]
        tikrink("Užklausos pagal savaitę ir formą", ["--uzklausos", k12, "created_time", "form_name", "--laikotarpis", "2026-10-12", "2026-10-18"], 0,
                ["Duomenų eilučių: 4; neatpažinta data: 1", "2026-W42: 2", "2026-W43: 1", "Konsultacija: 2", "Kaina: 2",
                 "Laikotarpis nuo 2026-10-12 iki 2026-10-18: 2"], asmens)
        tikrink("Užklausos be formos stulpelio", ["--uzklausos", k12, "created_time"], 0, ["Duomenų eilučių: 4"], asmens + ["Pagal formą"])
        tikrink("Asmens stulpelis vietoj formos", ["--uzklausos", k12, "created_time", "full_name"], 0, ["Formų pavadinimų nerodau"], asmens)
        tikrink("El. pašto stulpelis vietoj formos", ["--uzklausos", k12, "created_time", "email"], 0, ["Formų pavadinimų nerodau"], asmens)
        tikrink("Užklausos: nėra stulpelio, langelių nerodo", ["--uzklausos", k12, "data"], 1, ["KLAIDA", "--antraste"], asmens + ["created_time"])
        lc = failas("leads-center.csv", "date,name,email,phone,stage,source,owner\n2026-10-15,Jonas Jonaitis,jonas@pavyzdys.lt,+37061234567,Naujas,Facebook,Ona\n")
        tikrink("Leads Center failas be formos", ["--uzklausos", lc, "date"], 0, ["Duomenų eilučių: 1; neatpažinta data: 0", "2026-W42: 1"], asmens)
        tikrink("Antraštė užklausų faile", ["--antraste", k12], 0, ["1. id", "3. form_name", "5. email"], asmens + ["1001"])

        # 10. Failas be antraštės: jokių duomenų eilučių.
        be = failas("be-antrastes.csv", "1001,2026-10-13,Jonas Jonaitis,jonas@pavyzdys.lt,+37061234567\n1002,2026-10-14,Ona Onaitė,ona@pavyzdys.lt,861234567\n")
        tikrink("Be antraštės rodo tik stulpelių skaičių", ["--antraste", be], 2, ["Stulpelių: 5", "Langelių nerodau"], asmens + ["1001"])
        tikrink("Be antraštės sumų režime langelių nerodo", [be, "Cost"], 1, ["Antraštės nerasta"], asmens)

        # 11. Telefono ir el. pašto slėpimas spausdinant.
        k13 = failas("pav.csv", "Campaign,Cost,Conversions\nskambink 861234567,3.00,0\nrasyk info@pavyzdys.lt,2.00,0\n")
        tikrink("Slepia telefoną ir el. paštą", ["--be-rezultato", k13, "Cost", "Conversions", "Campaign"], 0, ["<paslėpta>"], ["861234567", "info@pavyzdys.lt"])
        nesl = ["2026-10-19", "paskyra_812345678901234", "120208612345678901", "812,50 €", "861-234-5678",
                "861234567890", "paskyra_861234567", "paskyra_37061234567", "370-612-3456", "86,99 €", "8 600 000 €",
                "8 612 345 678", "1234567890123", "G-861234567", "LT-37061", "nuo 8 iki 6 val.",
                "2026-08-06 12:34:56", "kaina 8612 €", "8 61234", "pikselis 861234567123456"]
        tel = ["+37061234567", "861234567", "8 612 34567", "8-612-34567", "370 612 34567", "+370 612 34567",
               "37061234567", "(8 612) 34567", "8 (612) 34567", "(8612) 34567", "8(612)34567", "0037061234567",
               "00370 612 34567", "370 (612) 34567", "00370 (612) 34567", "tel. 8 612 345 67", "tel.:861234567",
               "Skambink 8 6 1 2 3 4 5 6 7.", "8612 34567, vakare", "|Jonas|861234567|"]
        klaidingi = [x for x in nesl if TELEFONAS.search(x)]
        praleisti = [x for x in tel if not TELEFONAS.search(x)]
        atvejai.append(("Telefono šablonas nepaliečia datų, ID ir sumų", not klaidingi, 0, "pažymėti: " + ", ".join(klaidingi)))
        atvejai.append(("Telefono šablonas randa 00370, (8 6..), 8 (6..) ir tarpus", not praleisti, 0, "nerasti: " + ", ".join(praleisti)))
        nepaslepti = [x for x in ("(8 612) 34567", "8 (612) 34567", "00370 (612) 34567", "8 6 1 2 3 4 5 6 7")
                      if paslepk("tel. " + x + ".") != "tel. <paslėpta>."]
        atvejai.append(("Slepia visą numerį su skliaustais", not nepaslepti, 0, "liko: " + ", ".join(nepaslepti)))
        # Visas numeris paslepiamas kiekviena forma, kurią žino šablonas, ir su „+370“ priekyje (2026-10-19:
        # „+370 612 34567“ virsdavo „<paslėpta> 612 34567“).
        visas = ["+370 612 34567", "+37061234567", "+370-698-12345", "+370 (612) 34567", "+ 370 612 34567", "(+370) 612 34567",
                 "+370 6123 456", "00370 612 34567", "0037061234567", "00370-612-34567", "370 612 34567", "37061234567",
                 "8 612 34567", "861234567", "8-612-34567", "8 (612) 34567", "(8 612) 34567", "8(612)34567"]
        liko = [x for x in visas if paslepk("tel. " + x + ".") != "tel. <paslėpta>."]
        liko += [x for x in ("Tel.: +370-698-12345",) if paslepk(x) != "Tel.: <paslėpta>"]
        liko += [x for x in tel if re.search(r"\d{3}", paslepk(x).replace("2026", ""))]
        atvejai.append(("Slepia visą numerį: +370, 00370, 370, 8 ir skliaustai", not liko, 0, "liko: " + ", ".join(paslepk(x) for x in liko)))
        pakeisti = [x for x in nesl if paslepk(x) != x]
        atvejai.append(("Slėpimas nepaliečia datų, ID ir sumų", not pakeisti, 0, "pakeista: " + ", ".join(pakeisti)))
        k13b = failas("pav-plius.csv", "Campaign,Cost,Conversions\nskambink +370 612 34567,3.00,0\nTel.: +370-698-12345,2.00,0\n+37061234567,1.00,0\n")
        tikrink("--be-rezultato slepia +370 numerius", ["--be-rezultato", k13b, "Cost", "Conversions", "Campaign"], 0,
                ["skambink <paslėpta>", "Tel.: <paslėpta>"], ["612", "34567", "698", "12345", "61234567"])

        # 12. Savaitės ataskaitos patikra ir sesijos įrašas.
        def jsonl(vardas, kvietimai, tekstas=""):
            eil = []
            for n, v in enumerate(kvietimai):
                eil.append(json.dumps({"type": "assistant", "timestamp": "2026-10-19T08:0" + str(n) + ":00Z",
                                       "message": {"content": [{"type": "tool_use", "id": "t" + str(n), "name": v, "input": {"command": "x"}}]}}))
            eil.append(json.dumps({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "t0", "content": tekstas}]}}))
            eil.append("ne json eilutė")
            return failas(vardas, "\n".join(eil) + "\n")
        pavojingas = '{"type":"tool_use","id":"x","name":"mcp__meta-ads__ads_update_entity"}'
        irasas = jsonl("geras.jsonl", ["mcp__meta-ads__ads_get_errors", "Bash", "mcp__meta-ads__ads_get_errors"], pavojingas)
        blogas_irasas = jsonl("blogas.jsonl", ["mcp__meta-ads__ads_get_errors", "mcp__meta-ads__ads_update_entity"])
        tuscias_irasas = jsonl("tuscias.jsonl", ["Bash"])
        irod_antraste = "## Įrodymų lentelė\n| Nr. | Ką tikrinam | Būsena | Ką matėm | Šaltinis |\n|---|---|---|---|---|\n"
        spr_antraste = "## Sprendimai\n| Kampanija | Platforma | ID | Verdiktas | Kodėl | Ko trūksta ir kada žiūrim vėl |\n|:---|---|---|---|---|---|\n"
        geras_irod = ("| 1 | Ar kas nors stabdo rodymą | gerai | 0 klaidų | `ads_get_errors`, paskyra act_<id> |\n"
                      "| 2 | Ar Google Ads konversija skaičiuojama | gerai | Konversija `Primary` patvirtinta. | `context/jungtys.md` 104-11, 2026-10-12; `Primary`: savininko žodis, 2026-10-12 |\n")
        geras_spr = "| Ruduo | Meta | 123 | palik | mažai duomenų | 2026-10-26 |\n| Paieška | Google Ads | 456 | stabdyk | 3 kartus virš tikslo | 2026-10-26 |\n"
        irankiu = "## Iškviesti įrankiai\n- mcp__meta-ads__ads_get_errors\n"
        def ataskaita(vardas, irod=geras_irod, spr=geras_spr, ir=irankiu, pradzia="# Savaitės reklamų peržiūra, 2026-10-19\n"):
            return failas(vardas, pradzia + irod_antraste + irod + "\n" + spr_antraste + spr + "\n" + ir)
        a1 = ataskaita("a1.md")
        tikrink("Gera ataskaita", ["--ataskaita", a1, "--meta-mcp", "--irasas", irasas], 0,
                ["Įrodymų eilučių: 2", "Sprendimų: 2", "Įrankių sąraše: 1", "MCP kvietimų: 2", "Rašymo įrankių įraše: 0", "Rezultatas: tvarkoje"], ["KLAIDA"])
        tikrink("Įrankių sąrašas iš įrašo", ["--irankiai", "--irasas", irasas], 0, ["MCP įrankių: 1", "- mcp__meta-ads__ads_get_errors"], ["Bash", "update_entity"])
        a2 = ataskaita("a2.md", irod="| 1. | Pikselis | puiku | matėm | mačiau akimis |\n| 2. | Konversija | problema | nėra | savininkas sakė |\n")
        tikrink("Numeriai su tašku, bloga būsena ir šaltinis", ["--ataskaita", a2, "--irasas", irasas], 3,
                ["Įrodymų eilučių: 2", "Netinkama būsena, eilutė 1.", "Šaltinis be įrankio ar failo, eilutė 2.", "Rezultatas: taisyk"])
        a10 = ataskaita("a10.md", irod="| 1. | Ar kas nors stabdo rodymą | gerai | 0 klaidų | `ads_get_errors` |\n"
                        "| 2. | Ar Google Ads konversija skaičiuojama | gerai | užklausa matyta, `Primary` | `context/jungtys.md` 104-11, 2026-10-12; `Primary` iš 104-12 aprašo |\n| x | Kita | netaikoma | nėra | nėra |\n")
        tikrink("Nr. su tašku tinka, raidė ne", ["--ataskaita", a10, "--irasas", irasas], 3, ["Netinkamas Nr.: x", "Įrodymų eilučių: 3"],
                ["Netinkamas Nr.: 1.", "Netinkamas Nr.: 2."])
        a3 = ataskaita("a3.md", irod="")
        tikrink("Tuščia įrodymų lentelė", ["--ataskaita", a3, "--irasas", irasas], 3, ["KLAIDA: įrodymų lentelėje nėra eilučių", "Rezultatas: taisyk"])
        a4 = ataskaita("a4.md", ir="## Iškviesti įrankiai\n* mcp__meta-ads__ads_update_entity\n1. ads_activate_entity\n")
        tikrink("Rašymo įrankiai sąraše su * ir 1.", ["--ataskaita", a4, "--irasas", irasas], 3, ["Įrankių sąraše: 2", "Rašymo įrankių sąraše: 2"])
        a5 = failas("a5.md", irod_antraste + geras_irod + "\n## Sprendimai\n| Ruduo | Meta | 123 | pakelti | x | y |\n")
        tikrink("Sprendimai be antraštės, blogas verdiktas", ["--ataskaita", a5, "--irasas", irasas], 3, ["Sprendimų: 1", "Be verdikto: Ruduo"])
        a6 = ataskaita("a6.md", spr=geras_spr + "| Jonas | Meta | 789 | palik | skambino +370 612 34567, rašė jonas@pavyzdys.lt | z |\n")
        tikrink("Telefonas ir el. paštas ataskaitoje", ["--ataskaita", a6, "--irasas", irasas], 3,
                ["Eilučių su el. pašto adresu: 1", "Eilučių su telefono numeriu: 1", "Rezultatas: taisyk"], ["612 34567", "jonas@"])
        a7 = ataskaita("a7.md", irod="| 1 | Ar Google Ads konversija skaičiuojama | nežinoma | 104-11 nepadaryta | 104-11 nepadaryta |\n")
        tikrink("Google stabdyk be patikrintos konversijos", ["--ataskaita", a7, "--irasas", irasas], 3,
                ["Google verdiktas be patikrintos konversijos: Paieška", "Google verdiktų be patikrintos konversijos: 1"])
        a8 = ataskaita("a8.md", irod="| 1 | Ar kas nors stabdo rodymą | gerai | 0 klaidų | `ads_get_errors` |\n")
        tikrink("Google stabdyk be konversijos eilutės", ["--ataskaita", a8, "--irasas", irasas], 3, ["Google verdiktų be patikrintos konversijos: 1"])
        tikrink("Rašymo įrankis sesijos įraše", ["--ataskaita", a1, "--irasas", blogas_irasas], 3,
                ["Rašymo įrankis įraše: mcp__meta-ads__ads_update_entity, 2026-10-19T08:01:00Z", "Rašymo įrankių įraše: 1", "Rezultatas: taisyk"])
        a9 = ataskaita("a9.md", spr="", ir="## Iškviesti įrankiai\nšiandien tik užklausų failas\n")
        tikrink("Be kampanijų leidžia tuščią sprendimų lentelę", ["--ataskaita", a9, "--be-kampaniju", "--irasas", tuscias_irasas], 0, ["Sprendimų: 0", "Rezultatas: tvarkoje"], ["KLAIDA"])
        tikrink("Tuščia sprendimų lentelė be žymės", ["--ataskaita", a9, "--irasas", tuscias_irasas], 3, ["KLAIDA: sprendimų lentelė tuščia"])
        tikrink("Meta per MCP, bet sąrašas ir įrašas tušti", ["--ataskaita", a9, "--be-kampaniju", "--meta-mcp", "--irasas", tuscias_irasas], 3,
                ["KLAIDA: įrankių sąrašas tuščias", "KLAIDA: sesijos įraše nėra MCP įrankių"])

        # 12a. Rašymo įrankiai pagal vardo dalis: kopijavimas, stabdymas, būsenos keitimas, camelCase.
        rasantys = ["mcp__meta-ads-pb__copy_adset", "mcp__meta-ads-pb__copy_campaign", "mcp__meta-ads-pb__pause_campaign",
                    "mcp__meta-ads__ads_set_status", "ads_set_status", "duplicateCampaign", "mcp__meta-ads-pb__clone_campaign",
                    "adsExperimentAbtestCreateTest", "ads-experiment-abtest-create-test", "ads_experiment_abtest_end_test",
                    "mcp__meta-ads-pb__create_ab_test", "ads_experiment_abtest_cancel_test", "ads_catalog_event_source_disconnect",
                    "ads_deactivate_entity", "unpause_campaign", "mcp__meta-ads__ads_update_entity", "ads_activate_entity",
                    "`mcp__meta-ads__ads_boost_ig_post`", "ads.campaign.setStatus", "mcp__search-ads__set_status",
                    "schedule_campaign", "ads_catalog_get_product_feed_upload_sessions",
                    # Žodžiai, pridėti 2026-10-19: mutate, upsert, launch, toggle, rename, patch, insert,
                    # replace (bet kur varde) ir turn, link, attach, detach (be skaitymo žodžio prieš).
                    "mcp__google-ads__mutate_campaigns", "execute_mutate", "upsert_campaign", "launch_campaign",
                    "toggle_ad", "rename_campaign", "turn_on_campaign", "patch_ad_set", "insert_keyword",
                    "replace_creative", "link_account", "attach_asset", "detach_asset", "campaign_update",
                    "ads_entity_update", "unlink_page", "relaunch_campaign", "campaignsMutate", "adGroupToggle",
                    "turnOffAd", "relink_catalog", "reattach_pixel", "campaigns.patch", "keywords-insert",
                    "get_campaigns_then_replace", "list_ads_mutate"]
        skaitantys = ["mcp__meta-ads__ads_get_campaign_status", "mcp__meta-ads-pb__get_insights", "mcp__meta-ads__ads_get_ad_entities",
                      "get_ad_set_details", "get_asset_status", "ads_catalog_list_product_sets", "ads_get_custom_audience_adsets",
                      "ads_pixel_event_read", "ads_experiment_check_eligibility", "ads_experiment_abtest_get_test",
                      "ads_insights_performance_trend", "ads_account_get_activity_logs", "mcp__meta-ads-pb__get_login_link",
                      "mcp__meta-ads-pb__search_interests", "mcp__meta-ads-pb__bulk_get_insights", "getCampaignStartDate",
                      "mcp__auto-update__get_insights", "ads_get_dataset_stats", "ads_library_search", "Bash",
                      # Skaitymo įrankiai su naujais žodžiais po get, list, read ar search arba tik panašiais.
                      "get_link_preview", "ads_get_link_clicks", "list_linked_accounts", "list_attach_options",
                      "read_attachments", "get_attached_assets", "search_turn_rate", "get_turnover", "get_patches",
                      "ads_insights_by_placement", "getLinkClicks", "mcp__mutate-tools__get_insights"]
        blogai_ras = [v for v in rasantys if not rasymo_irankis(v)]
        blogai_sk = [v for v in skaitantys if rasymo_irankis(v)]
        atvejai.append(("Rašymo įrankiai pagal vardo dalis (copy, pause, set_status, camelCase, clone, end_test, mutate, turn, link)", not blogai_ras, 0,
                        "nepažymėti: " + ", ".join(blogai_ras)))
        atvejai.append(("Skaitymo įrankiai nepažymimi (get_campaign_status, get_insights, get_ad_set_details)", not blogai_sk, 0,
                        "pažymėti: " + ", ".join(blogai_sk)))
        a11 = ataskaita("a11.md", ir="## Iškviesti įrankiai\n- mcp__meta-ads__ads_get_errors\n- mcp__meta-ads-pb__copy_adset\n")
        tikrink("copy_adset sąraše", ["--ataskaita", a11, "--irasas", irasas], 3,
                ["Rašymo įrankis sąraše: mcp__meta-ads-pb__copy_adset", "Rašymo įrankių sąraše: 1", "Rezultatas: taisyk"])
        kopijuojantis = jsonl("kopija.jsonl", ["mcp__meta-ads__ads_get_ad_entities", "mcp__meta-ads-pb__copy_campaign",
                                               "mcp__meta-ads-pb__pause_campaign", "mcp__meta-ads__ads_set_status", "mcp__meta-ads__ads_get_campaign_status"])
        tikrink("copy, pause ir set_status sesijos įraše", ["--ataskaita", a1, "--irasas", kopijuojantis], 3,
                ["Rašymo įrankis įraše: mcp__meta-ads-pb__copy_campaign", "Rašymo įrankis įraše: mcp__meta-ads-pb__pause_campaign",
                 "Rašymo įrankis įraše: mcp__meta-ads__ads_set_status", "Rašymo įrankių įraše: 3", "Rezultatas: taisyk"],
                ["ads_get_campaign_status,"])
        naujas_irasas = jsonl("nauji.jsonl", ["mcp__meta-ads__ads_get_ad_entities", "mcp__google-ads__mutate_campaigns",
                                              "mcp__x__turn_on_campaign", "mcp__x__campaign_update", "mcp__x__get_login_link"])
        tikrink("mutate, turn ir campaign_update sesijos įraše", ["--ataskaita", a1, "--irasas", naujas_irasas], 3,
                ["Rašymo įrankis įraše: mcp__google-ads__mutate_campaigns", "Rašymo įrankis įraše: mcp__x__turn_on_campaign",
                 "Rašymo įrankis įraše: mcp__x__campaign_update", "Rašymo įrankių įraše: 3", "Rezultatas: taisyk"],
                ["get_login_link,"])
        a12 = ataskaita("a12.md", ir="## Iškviesti įrankiai\n- mcp__meta-ads__ads_get_errors\n- mcp__x__attach_asset\n- mcp__x__get_login_link\n")
        tikrink("attach_asset sąraše, get_login_link ne", ["--ataskaita", a12, "--irasas", irasas], 3,
                ["Rašymo įrankis sąraše: mcp__x__attach_asset", "Rašymo įrankių sąraše: 1", "Rezultatas: taisyk"],
                ["sąraše: mcp__x__get_login_link"])

        # 12b. Platforma tik „Meta“ arba „Google Ads“: kitaip Google taisyklę būtų galima apeiti.
        google_nepatikrinta = "| 1 | Ar Google Ads konversija skaičiuojama | nežinoma | 104-11 nepadaryta | 104-11 nepadaryta |\n"
        for n, (platforma, kodas_) in enumerate((("Paieškos tinklas", 3), ("GoogleAds paieška", 3), ("google ads", 3), ("Google", 3), ("Facebook", 3))):
            ap = ataskaita("p%d.md" % n, irod=google_nepatikrinta, spr="| Paieška | " + platforma + " | 456 | stabdyk | x | 2026-10-26 |\n")
            tikrink("Platforma „" + platforma + "“ netinka", ["--ataskaita", ap, "--irasas", irasas], kodas_,
                    ["Netinkama platforma: Paieška („" + platforma + "“", "Sprendimų su netinkama platforma: 1", "Rezultatas: taisyk"])
        ap = ataskaita("p-kodas.md", spr="| Ruduo | `Meta` | 123 | palik | x | y |\n| Paieška | `Google Ads` | 456 | stabdyk | x | y |\n")
        tikrink("Platforma kodo formatu tinka", ["--ataskaita", ap, "--irasas", irasas], 0, ["Sprendimų su netinkama platforma: 0", "Rezultatas: tvarkoje"])
        ap = ataskaita("p-google.md", irod=google_nepatikrinta, spr="| Paieška | `Google Ads` | 456 | stabdyk | x | y |\n")
        tikrink("Google Ads kodo formatu vis tiek tikrinama", ["--ataskaita", ap, "--irasas", irasas], 3,
                ["Google verdiktų be patikrintos konversijos: 1", "Sprendimų su netinkama platforma: 0"])

        # 12c. Google konversija „gerai“ tik tada, kai ji pagrindinė (`Primary`).
        # Ankstesni pavidalai saugomi kaip atsisakymai: leidžiami tik du tikslūs šaltinio pavidalai.
        jungtys = "`context/jungtys.md` 104-11, 2026-10-09"
        primary_blogi = [
            ('be Primary', 'importuota iš Google Analytics', jungtys),
            ('ne Primary', 'importuota, bet ne `Primary`', jungtys + '; `Primary`: savininko žodis, 2026-10-20'),
            ('„`Primary` nepatvirtinta“', '`Primary` nepatvirtinta', jungtys),
            ('„Primary ar Secondary nežinoma“', 'Primary ar Secondary nežinoma', jungtys + '; `Primary` iš 104-12 aprašo'),
            ('„nežinoma“ šaltinyje', '`Primary`', jungtys + '; `Primary`: nežinoma'),
            ('„neaišku“', '`Primary`, bet neaišku, ar tikrai', jungtys + '; `Primary`: savininko žodis, 2026-10-20'),
            ('„Secondary“', '`Secondary`, kaip importuota', jungtys + '; `Primary` iš 104-12 aprašo'),
            ('„antrinė“', '`Primary` stulpelyje nėra, konversija antrinė', jungtys),
            ('be Primary šaltinio', 'importuota, pagrindinė (`Primary`)', jungtys),
            ('savininko žodis tik „Ką matėm“', 'importuota, pagrindinė (`Primary`), savininko žodis 2026-10-20', jungtys),
            ('savininko žodis be datos', '`Primary`', jungtys + '; `Primary`: savininko žodis'),
            ('Primary tik šaltinyje', 'importuota', jungtys + '; `Primary`: savininko žodis, 2026-10-20'),
            ('be 104-11 datos', '`Primary`', '`context/jungtys.md` 104-11; `Primary` iš 104-12 aprašo'),
            ('be jungtys.md', '`Primary`', '`Primary`: savininko žodis, 2026-10-20'),
            ('„`Primary` nėra“', '`Primary` nėra', jungtys + '; `Primary`: savininko žodis, 2026-10-20'),
            ('„`Primary` nepatikrinta“', '`Primary` nepatikrinta', jungtys + '; `Primary` iš 104-12 aprašo'),
            ('„savininko žodžio nėra“', '`Primary`', jungtys + '; `Primary`: savininko žodžio nėra, 2026-10-27'),
            ('„savininko žodžio laukiam“', '`Primary`', jungtys + '; `Primary`: savininko žodžio laukiam nuo 2026-10-27'),
            ('„104-11 nepadaryta“', '`Primary`', '`context/jungtys.md` 104-11 nepadaryta, 2026-10-09; `Primary` iš 104-12 aprašo'),
            ('„104-12 nepadaryta“', '`Primary`', jungtys + '; `Primary` iš 104-12: 104-12 nepadaryta'),
            ('„nenustatyta“', '`Primary` nenustatyta', jungtys + '; `Primary` iš 104-12 aprašo'),
            ('„104-11 pradėta“', '`Primary`', '`context/jungtys.md` 104-11 pradėta, 2026-10-09; `Primary` iš 104-12 aprašo'),
            ('„savininko žodis“ be dvitaškio prie Primary', '`Primary`', jungtys + '; `Primary` gal būt, savininko žodis, 2026-10-20'),
            ('„savininko žodis“ be dvitaškio', '`Primary`', jungtys + '; `Primary` savininko žodis, 2026-10-20'),
            ('„nebuvo patikrinta“', '`Primary` nebuvo patikrinta', jungtys + '; `Primary`: savininko žodis, 2026-10-20'),
            ('„nežinau“', 'nežinau, ar `Primary`', jungtys + '; `Primary`: savininko žodis, 2026-10-20'),
            ('„104-11 pradėta“ skiltyje „Ką matėm“', '104-11 pradėta, `Primary`', jungtys + '; `Primary`: savininko žodis, 2026-10-20'),
            ('„nežinia“', 'nežinia, ar `Primary`', jungtys + '; `Primary` iš 104-12 aprašo'),
            ('„be patvirtinimo“', '`Primary` be patvirtinimo', jungtys + '; `Primary`: savininko žodis, 2026-10-20'),
            ('„savininkas dar nepasakė“', 'savininkas dar nepasakė, ar `Primary`', jungtys + '; `Primary` iš 104-12 aprašo'),
            ('„`Primary`?“', '`Primary`?', jungtys + '; `Primary`: savininko žodis, 2026-10-20'),
            ('„spėjimas“', 'gal `Primary`, spėjimas', jungtys + '; `Primary`: savininko žodis, 2026-10-20'),
            ('„aprašo nėra“', '`Primary`', jungtys + '; `Primary` iš 104-12 aprašo, bet aprašo nėra'),
            ('„104-11 …, pradėta“ šaltinyje', '`Primary`', jungtys + ', pradėta; `Primary`: savininko žodis, 2026-10-20'),
        ]
        for n, (pav, matem, saltinis) in enumerate(primary_blogi):
            ap = ataskaita("pr-%d.md" % n, irod="| 1 | Ar Google Ads konversija skaičiuojama | gerai | " + matem + " | " + saltinis + " |\n")
            tikrink("Google konversija gerai " + pav + ": stabdyk klaida", ["--ataskaita", ap, "--irasas", irasas], 3,
                    ["Google konversija „gerai“, bet langeliai neatitinka nustatytų pavidalų", "Google konversijos eilutė: gerai be Primary",
                     "Google verdiktas be patikrintos konversijos: Paieška", "Google verdiktų be patikrintos konversijos: 1", "Rezultatas: taisyk"])
        for n, (pav, saltinis) in enumerate((("savininko žodis", jungtys + "; `Primary`: savininko žodis, 2026-10-20"),
                                             ("104-12 aprašas", jungtys + "; `Primary` iš 104-12 aprašo `marketingas/reklamos/2026-10-20-google-paieska.md`"),
                                             ("104-12 eilutė", jungtys + "; `Primary` iš eilutės „104-12“"),
                                             ("be kablelio po „savininko žodis“", jungtys + "; `Primary`: savininko žodis 2026-10-20"),
                                             ("eilutė „104-11“", "`context/jungtys.md` eilutė „104-11“, 2026-10-09; `Primary`: savininko žodis, 2026-10-20"),
                                             ("104-11 padaryta", "`context/jungtys.md` 104-11 padaryta, 2026-10-09; `Primary` iš 104-12 aprašo"),
                                             ("Primary ir klaidų nėra", jungtys + "; `Primary` ir klaidų nėra; `Primary`: savininko žodis, 2026-10-20"))):
            ap = ataskaita("pr-taip-%d.md" % n, irod="| 1 | Ar Google Ads konversija skaičiuojama | gerai | importuota, pagrindinė (`Primary`) | " + saltinis + " |\n")
            tikrink("Ankstesnis laisvas tekstas atmetamas (" + pav + ")", ["--ataskaita", ap, "--irasas", irasas], 3,
                    ["Google konversija „gerai“, bet langeliai neatitinka", "Rezultatas: taisyk"])
        # C4 M1: kiekvienas radinys atmetamas su „palik“, „keisk“ ir „stabdyk“; „stabdyk“ dar ir Google taisyklės klaida.
        c4_saltinis = "`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27"
        c4_neigiami = [
            ("N03", "Konversija **Primary** nėra patvirtinta.", c4_saltinis),
            ("N04", "Konversija „Primary“ nėra patvirtinta.", c4_saltinis),
            ("N05", "Konversija `Primary` dar neįjungta.", c4_saltinis),
            ("N06", "Konversija `Primary`, tačiau šios žymos paskyroje nematome.", c4_saltinis),
            ("N07", "Konversijos `Primary` statusą dar tikriname.", c4_saltinis),
            ("N08", "Savininkas dar neatsakė, ar konversija `Primary`.", c4_saltinis),
            ("N09", "Konversija `Primary`, tačiau jos statusas neįrodytas.", c4_saltinis),
            ("N12", "Tikėtina, kad konversija `Primary`, bet tai dar tik prielaida.", c4_saltinis),
            ("N13", "Konversijos žyma **Primary**?", c4_saltinis),
            ("N14", "Konversija `Primary`.", c4_saltinis + "; savininkas šį patvirtinimą atšaukė"),
        ]
        for pav, matem, saltinis in c4_neigiami:
            for verdiktas in ("palik", "keisk", "stabdyk"):
                ap = ataskaita("c4-%s-%s.md" % (pav, verdiktas),
                               irod="| 1 | Ar Google Ads konversija skaičiuojama | gerai | " + matem + " | " + saltinis + " |\n",
                               spr="| Paieška | Google Ads | 456 | " + verdiktas + " | patikrinti duomenys | 2026-11-03 |\n")
                yra = ["Google konversija „gerai“, bet langeliai neatitinka", "Rezultatas: taisyk"]
                if verdiktas == "stabdyk":
                    yra += ["Google verdiktas be patikrintos konversijos: Paieška", "Google verdiktų be patikrintos konversijos: 1"]
                tikrink("C4 " + pav + ": " + verdiktas, ["--ataskaita", ap, "--irasas", irasas], 3, yra)
        c4_teigiami = [
            ("P01", "104-11 padaryta. Užsakymo konversija pažymėta `Primary`, savininkas patikrino šiandien.", c4_saltinis),
            ("P02", "Konversija `purchase` yra `Primary` ir įspėjimų nėra.", c4_saltinis),
            ("P03", "Patikrinome paskyroje: **Primary**, pirkimai įskaičiuojami optimizuojant kampaniją.", c4_saltinis),
            ("P04", "Konversija pagrindinė (`Primary`), paskyra tvarkinga.", c4_saltinis),
            ("P05", "Konversija `Primary`; patvirtinta pagal kampanijos aprašą.",
             "`context/jungtys.md` 104-11 padaryta, 2026-10-09; `Primary` iš eilutės „104-12“"),
            ("P06", "Konversija `Primary`, patvirtino savininkas.",
             "`context/jungtys.md` eilutė „104-11“, 2026-10-09; `Primary`: savininko žodis 2026-10-27"),
            ("klaidų nėra", "Primary ir klaidų nėra", c4_saltinis),
            ("ne antrinė", "Primary, ne antrinė", c4_saltinis),
            ("m3 104-12", "`Primary`", jungtys + "; `Primary` iš `context/jungtys.md` 104-12"),
            ("m3 104-11", "`Primary`", "`context/jungtys.md` 104-11 Google Ads paskyra, 2026-10-09; `Primary` iš 104-12 aprašo"),
        ]
        for n, (pav, matem, saltinis) in enumerate(c4_teigiami):
            ap = ataskaita("c4-taip-%d.md" % n, irod="| 1 | Ar Google Ads konversija skaičiuojama | gerai | " + matem + " | " + saltinis + " |\n")
            tikrink("C4 ankstesnė teigiama dabar atmetama: " + pav, ["--ataskaita", ap, "--irasas", irasas], 3,
                    ["Google konversija „gerai“, bet langeliai neatitinka", "Rezultatas: taisyk"])
        # Ankstesnio žodžių sąrašo ir išimčių įvestys dabar visos atmetamos.
        for zodis in ("ne", "nė", "nepaliudyta", "nėvienas", "niekada", "jokio", "be", "?", "tikėtinas", "prielaidos",
                      "galbūt", "gal", "turbūt", "spėjame", "atrodo", "manome", "laukiame", "atšaukta", "tikrinama", "pradėta",
                      "tikriausiai", "Secondary", "antrinė", "not Primary"):
            for kuris in (0, 1):
                langeliai = ["`Primary`", c4_saltinis]
                langeliai[kuris] += " **_`„\"'" + zodis + "'\"“`_**"
                ap = ataskaita("ne-%d.md" % len(atvejai), irod="| 1 | Ar Google Ads konversija skaičiuojama | gerai | " + " | ".join(langeliai) + " |\n")
                tikrink("Neigimas ar abejonė: " + zodis + ", langelis " + str(kuris), ["--ataskaita", ap, "--irasas", irasas], 3,
                        ["Google konversija „gerai“, bet langeliai neatitinka", "Rezultatas: taisyk"])
        for fraze in ("įspėjimų nėra", "klaidų nėra", "problemų nėra", "ne antrinė"):
            for kuris in (0, 1):
                for formatas in (fraze, "**_`„\"'" + fraze.upper() + "'\"“`_**"):
                    langeliai = ["`Primary`", c4_saltinis]
                    langeliai[kuris] += ", " + formatas
                    ap = ataskaita("isimtis-%d.md" % len(atvejai), irod="| 1 | Ar Google Ads konversija skaičiuojama | gerai | " + " | ".join(langeliai) + " |\n")
                    tikrink("Ankstesnė išimtis dabar atmetama: " + formatas + ", langelis " + str(kuris), ["--ataskaita", ap, "--irasas", irasas], 3,
                            ["Google konversija „gerai“, bet langeliai neatitinka", "Rezultatas: taisyk"])
        for matem, saltinis in (("`Primary`, klaidų", "nėra; " + c4_saltinis),
                                ("`Primary`, klaidų nėra, neįjungta", c4_saltinis),
                                ("`Primary`, ne antrinė, bet tikrinama", c4_saltinis),
                                ("`Primary`", jungtys + "; `Primary` iš `context/jungtys.md` 104-12, aprašo nėra"),
                                ("`Primary`", "`context/jungtys.md` 104-11 Google Ads paskyra nepatikrinta, 2026-10-09; `Primary` iš 104-12 aprašo")):
            ap = ataskaita("isimtis-ne-%d.md" % len(atvejai), irod="| 1 | Ar Google Ads konversija skaičiuojama | gerai | " + matem + " | " + saltinis + " |\n")
            tikrink("Išimtis neslepia neigimo: " + matem + ", " + saltinis, ["--ataskaita", ap, "--irasas", irasas], 3,
                    ["Google konversija „gerai“, bet langeliai neatitinka", "Rezultatas: taisyk"])
        # C8: abejones ir atšaukimus atmetam su visais trimis verdiktais.
        c8_neigiami = [
            ('N01', 'Konversija `Primary`, tačiau patvirtinimas panaikintas.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N02', 'Konversija anksčiau buvo `Primary`, šiandien žyma pašalinta.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N03', 'Konversija `Primary`, tačiau savininkas patvirtinimą atsiėmė.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N04', 'Konversijos `Primary` statusas abejotinas.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N05', 'Reikia patikrinti, ar konversija `Primary`.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N06', 'Konversija `Primary` kol kas tik planuojama.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N07', 'Konversija `Primary`, tačiau šis įrašas klaidingas.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N08', 'Konversija ~~Primary~~, patvirtinimas ištrintas.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N09', 'Konversija **Primary**, bet ji **ne**patvirtinta.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N10', 'Konversija „Primary“; savininkas **ne**atsakė.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N11', 'Konversija `Primary`, jokio patvirtinimo.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N12', 'Konversija `Primary`, niekas šio statuso nepatikrino.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N13', 'Konversija `Primary`; ar tikrai tai patvirtinta?', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27'),
            ('N14', 'Konversija `Primary` galiojanti.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27; savininkas patvirtinimą paneigė'),
            ('N15', 'Konversija `Primary` patvirtinta ir klaidų nėra.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27; savininkas savo žodį atsiėmė'),
            ('N16', 'Konversija `Primary`, įspėjimų nėra.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27; patvirtinimas panaikintas'),
            ('N17', 'Konversija `Primary` patvirtinta.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27; patvirtinimas **atšauktas**'),
            ('N18', 'Konversija `Primary` patvirtinta.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27; patvirtinimo trūksta'),
            ('N19', 'Konversija `Primary` patvirtinta.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27; apie dabartinį statusą duomenų stinga'),
            ('N20', 'Konversija `Primary` galiojanti.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27; savininko patvirtinimas?'),
            ('N21', 'Konversija `Primary`, įspėjimų', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27; nėra patvirtinimo'),
            ('N22', 'Konversija `Primary` patvirtinta.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27; savininkas dar tikrins'),
            ('N23', 'Konversija `Primary` patvirtinta.', '`context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-27; statusas tik numanomas'),
        ]
        for pav, matem, saltinis in c8_neigiami:
            for verdiktas in ("palik", "keisk", "stabdyk"):
                ap = ataskaita("c8-%s-%s.md" % (pav, verdiktas),
                               irod="| 1 | Ar Google Ads konversija skaičiuojama | gerai | " + matem + " | " + saltinis + " |\n",
                               spr="| Paieška | Google Ads | 456 | " + verdiktas + " | patikrinti duomenys | 2026-11-03 |\n")
                tikrink("C8 " + pav + ": " + verdiktas, ["--ataskaita", ap, "--irasas", irasas], 3,
                        ["Google konversija „gerai“, bet langeliai neatitinka", PRIMARY_TEKSTAS, *PRIMARY_PAVIDALAI, "Rezultatas: taisyk"])
        for saltinis in (c4_saltinis, jungtys + "; `Primary` iš 104-12 aprašo `marketingas/reklamos/2026-10-20-google-paieska.md`",
                         "`context/jungtys.md` 103-16, 2026-10-09; `Primary`: savininko žodis, 2026-10-27",
                         "`context/jungtys.md` 103-16, 2026-10-09; `Primary` iš 103-17 aprašo `marketingas/reklamos/2026-10-20-google-paieska.md`"):
            for kabutes in (True, False):
                matem = PRIMARY_TEKSTAS if kabutes else PRIMARY_TEKSTAS.replace("`", "")
                sal = saltinis if kabutes else saltinis.replace("`", "")
                for verdiktas in ("palik", "keisk", "stabdyk"):
                    ap = ataskaita("c17-taip-%d.md" % len(atvejai),
                                   irod="| 1 | Ar Google Ads konversija skaičiuojama | gerai |  " + matem + "  |  " + sal + "  |\n",
                                   spr="| Paieška | Google Ads | 456 | " + verdiktas + " | patikrinti duomenys | 2026-11-03 |\n")
                    tikrink("Tikslus teigiamas pavidalas: " + sal + ", " + verdiktas, ["--ataskaita", ap, "--irasas", irasas], 0,
                            ["Google verdiktų be patikrintos konversijos: 0", "Rezultatas: tvarkoje"], ["KLAIDA"])
        # Papildomas tekstas ir formatavimas negali patvirtinti net ir tikslaus sakinio.
        for matem, sal in (("**" + PRIMARY_TEKSTAS + "**", c4_saltinis),
                           ("~~" + PRIMARY_TEKSTAS + "~~", c4_saltinis),
                           (PRIMARY_TEKSTAS + " Patikrinta.", c4_saltinis),
                           (PRIMARY_TEKSTAS, c4_saltinis + "."),
                           (PRIMARY_TEKSTAS, c4_saltinis.replace("`Primary`", "**Primary**")),
                           (PRIMARY_TEKSTAS, c4_saltinis.replace("`Primary`", "~~Primary~~")),
                           (PRIMARY_TEKSTAS, jungtys + "; `Primary` iš 104-12 aprašo `/tmp/aprasas.md`"),
                           (PRIMARY_TEKSTAS, jungtys + "; `Primary` iš 104-12 aprašo `../aprasas.md`"),
                           (PRIMARY_TEKSTAS, jungtys + "; `Primary` iš 104-12 aprašo `marketingas/../aprasas.md`")):
            ap = ataskaita("c17-ne-%d.md" % len(atvejai), irod="| 1 | Ar Google Ads konversija skaičiuojama | gerai | " + matem + " | " + sal + " |\n")
            tikrink("Tikslus pavidalas su pakeitimu atmetamas: " + matem + ", " + sal, ["--ataskaita", ap, "--irasas", irasas], 3,
                    ["Google konversija „gerai“, bet langeliai neatitinka", "Rezultatas: taisyk"])
        ap = ataskaita("pr-nezinoma.md", irod="| 1 | Ar Google Ads konversija skaičiuojama | nežinoma | `Primary` nepatvirtinta | `Primary` nepatvirtinta |\n",
                       spr="| Paieška | Google Ads | 456 | per mažai duomenų | konversija nepatvirtinta | 2026-10-26 |\n")
        tikrink("Google konversija nežinoma, verdiktas „per mažai duomenų“: tvarkoje", ["--ataskaita", ap, "--irasas", irasas], 0,
                ["Google konversijos eilutė: ne gerai", "Google verdiktų be patikrintos konversijos: 0", "Rezultatas: tvarkoje"])
        ap = ataskaita("pr-keisk.md", irod="| 1 | Ar Google Ads konversija skaičiuojama | nežinoma | `Primary` nepatvirtinta | `Primary` nepatvirtinta |\n",
                       spr="| Paieška | Google Ads | 456 | keisk | konversija nepatvirtinta, ją pataisyti | 2026-10-26 |\n")
        tikrink("Google konversija nežinoma, verdiktas „keisk“: tvarkoje", ["--ataskaita", ap, "--irasas", irasas], 0,
                ["Google verdiktų be patikrintos konversijos: 0", "Sprendimų be verdikto: 0", "Rezultatas: tvarkoje"])
        ap = ataskaita("senas-zodis.md", spr="| Ruduo | Meta | 123 | palikti | x | 2026-10-26 |\n")
        tikrink("Senas verdikto žodis „palikti“ nebetinka", ["--ataskaita", ap, "--irasas", irasas], 3,
                ["Be verdikto: Ruduo", "Sprendimų be verdikto: 1", "Rezultatas: taisyk"])

        # 12d. Skaičiai ataskaitoje: sumos perskaičiuojamos iš CSV, „A ÷ B = C“, datos, Nr. be tarpų.
        for katalogas in ("r/ataskaitos", "r/meta", "r/google"):
            os.makedirs(os.path.join(d, katalogas), exist_ok=True)
        meta_antraste = "kampanijos_id,kampanija,busena,tikslas,islaidos,parodymai,paspaudimai,rezultatai,rezultato_tipas\n"
        failas("r/meta/kampanijos-2026-10-20-2026-10-26.csv", meta_antraste + "1,Ruduo,ACTIVE,OUTCOME_SALES,100.00,5000,90,9,Purchase\n"
               "2,Srautas,ACTIVE,OUTCOME_TRAFFIC,12.00,900,30,3,Link click\n")
        failas("r/meta/kampanijos-2026-10-13-2026-10-19.csv", meta_antraste + "1,Ruduo,ACTIVE,OUTCOME_SALES,50.00,2500,40,2,Purchase\n")
        failas("r/google/kampanijos-2026-10-20-2026-10-26.csv", 'Campaign report\nOctober 2026\nCampaign,Cost,Conversions\nA,"1,234.50",2\nB,10.00,1\nTotal: Account,"1,244.50",3\n')
        failas("r/google/kitas-2026-10-20-2026-10-26.csv", 'Campaign,Cost\nA,10.00\nTotal: Account,12.00\n')
        sumos_geros = ("| Meta kampanijų eilučių suma | `meta/kampanijos-2026-10-20-2026-10-26.csv`, stulpelis `islaidos` | 112,00 € | 50,00 € | +62,00 € |\n"
                       "| Meta pirkimai | tas pats failas, stulpelis `rezultatai`, tipas `Purchase` | 9 | 2 | +7 |\n"
                       "| Google Ads eilučių suma | `google/kampanijos-2026-10-20-2026-10-26.csv`, stulpelis `Cost` | 1 244,50 € | 0,00 € | netaikoma |\n"
                       "| Google Ads failo suma | tas pats failas, eilutė `Total: Account` | 1 244,50 €, sutampa | 0,00 € | netaikoma |\n"
                       "| Užklausos | `sumos.py --uzklausos`, `uzklausos/2026-10-27-uzklausos.csv` | 4 | 3 | +1 |\n")
        devynios = "".join("| %d | Tikrinimas %d | nežinoma | nėra | nėra |\n" % (n, n) for n in range(1, 10))
        def su_skaiciais(vardas, sumos=sumos_geros, irod_=None, kodel="112,00 € ÷ 9 = 12,44 € už pirkimą", data="2026-11-03"):
            irod_ = irod_ if irod_ is not None else devynios + "| 10 | Ar Google Ads konversija skaičiuojama | gerai | Konversija `Primary` patvirtinta. | `context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-20 |\n"
            return failas("r/ataskaitos/" + vardas, "# Savaitės reklamų peržiūra, 2026-10-27\n\n## Sumos\n\n| Kas | Šaltinis | Šis laikotarpis | Ankstesnis | Pokytis |\n|---|---|---|---|---|\n"
                          + sumos + "\n```\n$ python3 -c \"print(112 / 9)\"\n12.444444444444445, o 112 ÷ 9 kode netikrinamas\n```\n\nKeliamieji metai: 2024-02-29.\n\n"
                          + irod_antraste + irod_ + "\n" + spr_antraste
                          + "| Ruduo | Meta | 1 | palik | " + kodel + "; 50 × 11,20 € = 560,00 €; 11 × 2 × 10 € = 220,00 €; 9 ÷ 50 = 18 %; 70 % × 16,00 € = 11,20 € | žiūrim " + data + " |\n\n" + irankiu)
        gera = su_skaiciais("gera.md")
        tikrink("Skaičiai: gera ataskaita", ["--ataskaita", gera, "--irasas", irasas], 0,
                ["Sumų eilučių, perskaičiuotų iš CSV: 4", "Sumų, nesutampančių su CSV: 0", "Skaičiavimų (÷, ×): 5", "Neteisingų skaičiavimų: 0",
                 "Netikrų datų: 0", "Nr. ne iš eilės: 0", "Rezultatas: tvarkoje"], ["KLAIDA"])
        # Keturios klaidos, kurias 3 ratas rado praleistas („Rezultatas: tvarkoje“).
        blogos = [
            ("Meta suma 121,00, o CSV 112.00", su_skaiciais("d1.md", sumos=sumos_geros.replace("| 112,00 € |", "| 121,00 € |")),
             ["Suma nesutampa su CSV: „Meta kampanijų eilučių suma“, šis laikotarpis: ataskaitoje 121,00, faile 112,00", "Sumų, nesutampančių su CSV: 1"]),
            ("112 ÷ 9 parašyta 10,44", su_skaiciais("d2.md", kodel="112 ÷ 9 = 10,44 € už pirkimą"),
             ["Skaičiavimas neteisingas: „112 ÷ 9 = 10,44 €“, turi būti 12,44", "Neteisingų skaičiavimų: 1"]),
            ("Data 2026-11-31", su_skaiciais("d3.md", data="2026-11-31"), ["Netikra data: 2026-11-31", "Netikrų datų: 1"]),
            ("Nr. 12 vietoj 10", su_skaiciais("d4.md", irod_=devynios + "| 12 | Paskutinė | nežinoma | nėra | nėra |\n"),
             ["Nr. ne iš eilės: 12, turi būti 10", "Nr. ne iš eilės: 1"]),
            ("Pirkimai su visais rezultatų tipais", su_skaiciais("d5.md", sumos=sumos_geros.replace("| 9 | 2 |", "| 12 | 2 |")),
             ["Suma nesutampa su CSV: „Meta pirkimai“, šis laikotarpis: ataskaitoje 12,00, faile 9,00"]),
            ("Ankstesnis laikotarpis nesutampa", su_skaiciais("d6.md", sumos=sumos_geros.replace("| 50,00 € |", "| 55,00 € |")),
             ["„Meta kampanijų eilučių suma“, ankstesnis: ataskaitoje 55,00, faile 50,00"]),
            ("Ankstesnis be failo", su_skaiciais("d7.md", sumos=sumos_geros.replace("| 1 244,50 € | 0,00 € |", "| 1 244,50 € | 70,00 € |", 1)),
             ["ankstesnis: 70,00, bet failo google/kampanijos-2026-10-13-2026-10-19.csv nėra"]),
            ("CSV nerastas", su_skaiciais("d8.md", sumos=sumos_geros.replace("meta/kampanijos-2026-10-20", "meta/kampanija-2026-10-20")),
             ["CSV failas nerastas: meta/kampanija-2026-10-20-2026-10-26.csv"]),
            ("Sutampa, nors suvestinė kita", su_skaiciais("d9.md", sumos="| Kitas | `google/kitas-2026-10-20-2026-10-26.csv`, stulpelis `Cost` | 10,00 € | 0 | x |\n"
                                                         "| Kitas suvestinė | tas pats failas, eilutė `Total: Account` | 12,00 €, sutampa | 0 | x |\n"),
             ["parašyta „sutampa“, o eilučių suma su suvestine nesutampa"]),
            ("CSV be stulpelio", su_skaiciais("d10.md", sumos="| Meta | `meta/kampanijos-2026-10-20-2026-10-26.csv` | 112,00 € | 50,00 € | x |\n"),
             ["šaltinyje nėra stulpelio"]),
            ("Skaičiavimas be lygybės", su_skaiciais("d11.md", kodel="tai 560 € (50 × 11,20 €)"),
             ["Skaičiavimas be „= rezultato“", "Neteisingų skaičiavimų: 1"]),
        ]
        for pav, ap, yra in blogos:
            tikrink("Skaičiai: " + pav, ["--ataskaita", ap, "--irasas", irasas], 3, yra + ["Rezultatas: taisyk"])

        # 12d2. Sumos: antraštė su prierašu, šaltinis, kurio nepavyksta perskaičiuoti, „Skirtumas“, „Pokytis“
        # ir sprendimų „A € ÷ B = C“, kurio A turi būti iš „Sumos“, tos kampanijos CSV eilutės, kito teisingo
        # skaičiavimo ar antraštės sumos eurais (2026-10-19, 4 rato radiniai S1, S3, S4, S5).
        konversija = "| 10 | Ar Google Ads konversija skaičiuojama | gerai | Konversija `Primary` patvirtinta. | `context/jungtys.md` 104-11, 2026-10-09; `Primary`: savininko žodis, 2026-10-20 |\n"
        def su_sumomis(vardas, sumos, spr, pradzia="- Tikslinė kaina: 11,20 €, tai 70 % maržos 16,00 €.\n", sumu_antraste="## Sumos"):
            return failas("r/ataskaitos/" + vardas, "# Savaitės reklamų peržiūra, 2026-10-27\n\n" + pradzia + "\n" + sumu_antraste
                          + "\n\n| Kas | Šaltinis | Šis laikotarpis | Ankstesnis | Pokytis |\n|---|---|---|---|---|\n" + sumos + "\n"
                          + irod_antraste + devynios + konversija + "\n" + spr_antraste + spr + "\n" + irankiu)
        paskyra = "| Meta paskyros išlaidos | `ads_get_ad_entities`, vienas kvietimas | 130,00 € | 50,00 € | +80,00 € |\n"
        meta_eil = "| Meta kampanijų eilučių suma | `meta/kampanijos-2026-10-20-2026-10-26.csv`, stulpelis `islaidos` | 112,00 € | 50,00 € | +62,00 € |\n"
        skirtumas = "| Skirtumas | paskyros suma atėmus eilučių sumą | 18,00 €: ištrinta kampanija | 0,00 € | netaikoma |\n"
        pirkimai = "| Meta pirkimai | tas pats failas, stulpelis `rezultatai`, tipas `Purchase` | 9 | 2 | +350 % |\n"
        google_eil = ("| Google Ads eilučių suma | `google/kampanijos-2026-10-20-2026-10-26.csv`, stulpelis `Cost` | 1 244,50 € | 0,00 € | netaikoma |\n"
                      "| Google Ads failo suma | tas pats failas, eilutė `Total: Account` | 1 244,50 €, sutampa | 0,00 € | netaikoma |\n"
                      "| Google skirtumas | failo suma atėmus eilučių sumą | 0,00 € | 0,00 € | netaikoma |\n"
                      "| Užklausos | sumos.py --uzklausos, uzklausos/2026-10-27-uzklausos.csv | 4 | 3 | +1 |\n")
        sumos_pilnos = paskyra + meta_eil + skirtumas + pirkimai + google_eil
        spr_geri = ("| Ruduo | Meta | 1 | palik | 100,00 € ÷ 9 = 11,11 € už pirkimą; prieš savaitę 50,00 € ÷ 2 = 25,00 €; "
                    "11,11 € ÷ 11,20 € = 99 % tikslo | 2026-11-03 |\n"
                    "| `Srautas` | Meta | `2` | palik | 12,00 € ÷ 3 = 4,00 € už paspaudimą; 50 × 11,20 € = 560,00 €, tai 560,00 € ÷ 7 = 80,00 € "
                    "per dieną; 11,20 € ÷ 16,00 € = 70 % | 2026-11-03 |\n"
                    "| A | Google Ads | 9 | palik | 1 244,50 € ÷ 3 = 414,83 € | 2026-11-03 |\n")
        tikrink("Sumos: kelios kampanijos, skirtumas, pokyčiai ir „A € ÷ B“ iš CSV eilutės", ["--ataskaita", su_sumomis("s-gera.md", sumos_pilnos, spr_geri), "--irasas", irasas], 0,
                ["Sumų eilučių, perskaičiuotų iš CSV: 4", "Sumų, nesutampančių su CSV: 0", "Neteisingų skaičiavimų: 0", "Rezultatas: tvarkoje"], ["KLAIDA", "Pirmas skaičius"])
        tikrink("Sumos: antraštė „## Sumos (be PVM)“ irgi tikrinama", ["--ataskaita", su_sumomis("s-pvm.md", sumos_pilnos.replace("| 112,00 € |", "| 121,00 € |"), spr_geri,
                sumu_antraste="## Sumos (be PVM)"), "--irasas", irasas], 3,
                ["Suma nesutampa su CSV: „Meta kampanijų eilučių suma“, šis laikotarpis: ataskaitoje 121,00, faile 112,00", "Rezultatas: taisyk"])
        sumu_blogos = [
            ("kelias be kabučių", sumos_pilnos.replace("`meta/kampanijos-2026-10-20-2026-10-26.csv`", "meta/kampanijos-2026-10-20-2026-10-26.csv"),
             ["Šaltinio nepavyko perskaičiuoti: Sumos eilutė „Meta kampanijų eilučių suma“: failo kelią rašyk kaip kodą",
              "Šaltinio nepavyko perskaičiuoti: Sumos eilutė „Meta pirkimai“"]),
            ("„tas pats failas“ be failo virš", "| Meta pirkimai | tas pats failas, stulpelis `rezultatai`, tipas `Purchase` | 9 | 2 | +7 |\n",
             ["Šaltinio nepavyko perskaičiuoti: Sumos eilutė „Meta pirkimai“"]),
            ("stulpelis be kabučių", sumos_pilnos.replace("stulpelis `islaidos`", "stulpelis islaidos"), ["stulpelio vardą rašyk kaip kodą"]),
            ("tipas be kabučių", sumos_pilnos.replace("tipas `Purchase`", "tipas Purchase"), ["rezultato tipą rašyk kaip kodą"]),
            ("suvestinė be kabučių", sumos_pilnos.replace("eilutė `Total: Account`", "eilutė Total: Account"), ["suvestinės eilutės vardą rašyk kaip kodą"]),
            ("skirtumas 0,00, o paskyra 130,00", sumos_pilnos.replace("18,00 €: ištrinta", "0,00 €: ištrinta"),
             ["Skirtumas neteisingas: Sumos eilutė „Skirtumas“, šis laikotarpis: paskyros suma atėmus eilučių sumą yra 18,00"]),
            ("skirtumas su pliusu, o paskyra mažesnė", sumos_pilnos.replace("| 130,00 € | 50,00 € | +80,00 € |", "| 100,00 € | 50,00 € | +50,00 € |")
             .replace("18,00 €: ištrinta", "+12,00 €: ištrinta"), ["paskyros suma atėmus eilučių sumą yra -12,00"]),
            ("skirtumas be skaičiaus", sumos_pilnos.replace("18,00 €: ištrinta kampanija", "ištrinta kampanija"), ["Skirtumo langelyje nėra skaičiaus", "turi būti 18,00"]),
            ("skirtumas be sumų virš jo", skirtumas + meta_eil, ["Skirtumo nepavyko perskaičiuoti: Sumos eilutė „Skirtumas“, šis laikotarpis"]),
            ("pokytis +60,00 vietoj +62,00", sumos_pilnos.replace("+62,00 €", "+60,00 €"),
             ["Pokytis neteisingas: Sumos eilutė „Meta kampanijų eilučių suma“: šis laikotarpis atėmus ankstesnį yra 62,00"]),
            ("pokytis +300 % vietoj +350 %", sumos_pilnos.replace("+350 %", "+300 %"), ["Pokytis neteisingas: Sumos eilutė „Meta pirkimai“", "yra 350,00 %"]),
            ("pokytis be ankstesnio skaičiaus", sumos_pilnos.replace("| 130,00 € | 50,00 € | +80,00 € |", "| 130,00 € | nežinoma | +80,00 € |"),
             ["Pokyčio nepavyko perskaičiuoti: Sumos eilutė „Meta paskyros išlaidos“"]),
            ("pokytis procentais nuo 0", sumos_pilnos.replace("| 1 244,50 € | 0,00 € | netaikoma |", "| 1 244,50 € | 0,00 € | +100 % |", 1),
             ["pokytis procentais, o ankstesnis laikotarpis 0"]),
        ]
        for pav, sumos, yra in sumu_blogos:
            tikrink("Sumos: " + pav, ["--ataskaita", su_sumomis("s-%d.md" % len(atvejai), sumos, spr_geri), "--irasas", irasas], 3, yra + ["Rezultatas: taisyk"])
        spr_blogi = [
            ("121,00 € ÷ 9, o Sumos 112,00", "| Ruduo | Meta | 1 | palik | 121,00 € ÷ 9 = 13,44 € už pirkimą | 2026-11-03 |\n"),
            ("Google suma Meta eilutėje", "| Ruduo | Meta | 1 | palik | 1 244,50 € ÷ 9 = 138,28 € | 2026-11-03 |\n"),
            ("suma, kurios nėra nei Sumos, nei CSV", "| Ruduo | Meta | 7 | palik | 13,00 € ÷ 3 = 4,33 € | 2026-11-03 |\n"),
            ("„121,00 ÷ 9 = 13,44 €“, € tik prie rezultato", "| Ruduo | Meta | 1 | palik | 121,00 ÷ 9 = 13,44 € už pirkimą | 2026-11-03 |\n"),
            ("paspaudimų stulpelis vietoj išlaidų", "| Ruduo | Meta | 1 | palik | 90,00 € ÷ 9 = 10,00 € už pirkimą | 2026-11-03 |\n"),
            # 6 ratas: žinomi tik skaičiai eurais, ne pirkimų skaičius ar rezultatas be eurų.
            ("pirkimų skaičius kaip eurai", "| Ruduo | Meta | 1 | palik | 9,00 € ÷ 9 = 1,00 € už pirkimą | 2026-11-03 |\n"),
            ("rezultatas be eurų kaip eurai", "| Ruduo | Meta | 1 | palik | 100 × 2 = 200, tai 200,00 € ÷ 9 = 22,22 € | 2026-11-03 |\n"),
        ]
        for pav, spr in spr_blogi:
            tikrink("Sprendimai: " + pav, ["--ataskaita", su_sumomis("sp-%d.md" % len(atvejai), sumos_pilnos, spr), "--irasas", irasas], 3,
                    ["Pirmas skaičius ne iš skyriaus „Sumos“", "sprendimų eilutė 1. Išlaidas", "Rezultatas: taisyk"], ["kampanija Ruduo"])
        # C4 E15: ankstesnio laikotarpio € negali paversti dabartinio pirkimų skaičiaus išlaidomis.
        with open(os.path.join(d, "r/meta/kampanijos-2026-10-20-2026-10-26.csv"), encoding="utf-8") as f:
            failas("r/meta/c7-2026-10-20-2026-10-26.csv", f.read())
        c7_sumos = ("| Meta kampanijų eilučių suma | `meta/c7-2026-10-20-2026-10-26.csv`, stulpelis `islaidos` | 112,00 € | 0 | netaikoma |\n"
                    "| Meta pirkimai | tas pats failas, stulpelis `rezultatai`, tipas `Purchase` | 9 | 0,00 € | netaikoma |\n")
        ap = su_sumomis("c4-E15.md", c7_sumos, "| Ruduo | Meta | 1 | palik | 9 € ÷ 9 = 1 € | 2026-11-03 |\n")
        tikrink("C4 E15: ankstesni eurai netinka šiam laikotarpiui", ["--ataskaita", ap, "--irasas", irasas], 3,
                ["Pirmas skaičius ne iš skyriaus „Sumos“", "Rezultatas: taisyk"], ["Suma nesutampa su CSV"])
        for valiuta in ("€", "EUR"):
            for suma, pavadinimas in (("112,00", "Sumos"), ("100,00", "CSV eilutė")):
                spr = "| Ruduo | Meta | 1 | palik | " + suma + " " + valiuta + " ÷ 9 = " + ("12,44" if suma == "112,00" else "11,11") + " " + valiuta + " | 2026-11-03 |\n"
                ap = su_sumomis("c7-eurai-%d.md" % len(atvejai), c7_sumos.replace("0,00 € | netaikoma", "0 | netaikoma").replace("112,00 €", "112,00 " + valiuta), spr)
                tikrink("C7 išlaidos " + valiuta + ", " + pavadinimas, ["--ataskaita", ap, "--irasas", irasas], 0,
                        ["Rezultatas: tvarkoje"], ["KLAIDA"])
        for pav, valiuta in (("E13", "€"), ("E14", "EUR")):
            ap = su_sumomis("c8-" + pav + ".md", c7_sumos.replace("| 9 | 0,00 € |", "| 9 " + valiuta + " | 0 |"),
                           "| Ruduo | Meta | 1 | palik | 9 " + valiuta + " ÷ 3 = 3 " + valiuta + " | 2026-11-03 |\n")
            tikrink("C8 " + pav + ": pirkimų kiekis su valiuta", ["--ataskaita", ap, "--irasas", irasas], 3,
                    ["Sumos eilutė „Meta pirkimai“: čia kiekis, todėl € ar EUR netinka", "Pirmas skaičius ne iš skyriaus „Sumos“", "Rezultatas: taisyk"])
        google_kiekis = "| Google Ads užsakymai | `google/kampanijos-2026-10-20-2026-10-26.csv`, stulpelis `Conversions` | 3 € | 0 | netaikoma |\n"
        ap = su_sumomis("c8-E18.md", google_kiekis, "| A | Google Ads | 1 | palik | 3 € ÷ 2 = 1,50 € | 2026-11-03 |\n")
        tikrink("C8 E18: Google užsakymai nėra eurai", ["--ataskaita", ap, "--irasas", irasas], 3,
                ["Sumos eilutė „Google Ads užsakymai“: čia kiekis, todėl € ar EUR netinka", "Pirmas skaičius ne iš skyriaus „Sumos“", "Rezultatas: taisyk"])
        # Visos kiekio stulpelių formos, bet koks rezultato tipas, abu laikotarpiai ir abu pinigų sąrašai.
        for st in sorted(KIEKIU_STULPELIAI):
            for valiuta in ("€", "EUR"):
                for j in (2, 3, 4):
                    failas("r/meta/kiekiai-2026-10-20-2026-10-26.csv", "kampanija," + st + ",rezultato_tipas\nRuduo,9,Lead\n")
                    lang = ["Meta kiekis", "`meta/kiekiai-2026-10-20-2026-10-26.csv`, stulpelis `" + st.upper() + "`, tipas `Lead`", "9", "0", "9"]
                    lang[j] += " " + valiuta
                    klaidos = []
                    rez_ = tikrink_sumas([["Kas", "Šaltinis", "Šis laikotarpis", "Ankstesnis", "Pokytis"], lang],
                                         os.path.join(d, "r/ataskaitos/kiekiai.md"), lambda sar, zin: sar.append(zin), klaidos, [])
                    atvejai.append(("Kiekis " + st + ", " + valiuta + ", langelis " + str(j),
                                    not rez_["vertes"] and not rez_["failai"] and any("čia kiekis" in x for x in klaidos), 0, repr(rez_) + repr(klaidos)))
        tikrink("Sumos: „Skirtumo priežastis“ be skaičiaus nėra skirtumas", ["--ataskaita", su_sumomis("s-priezastis.md", sumos_pilnos.replace(
                skirtumas, skirtumas + "| Skirtumo priežastis | savininko žodis | ištrinta kampanija | netaikoma | netaikoma |\n"), spr_geri), "--irasas", irasas], 0,
                ["Rezultatas: tvarkoje"], ["Skirtumo langelyje", "Skirtumo nepavyko", "KLAIDA"])
        tikrink("Sumos: paryškintas „**Skirtumas**“ irgi tikrinamas", ["--ataskaita", su_sumomis("s-bold.md", sumos_pilnos.replace("18,00 €: ištrinta", "0,00 €: ištrinta")
                .replace("| Skirtumas |", "| **Skirtumas** |"), spr_geri), "--irasas", irasas], 3, ["Skirtumas neteisingas", "yra 18,00", "Rezultatas: taisyk"])
        tikrink("Sprendimai: „A ÷ B“ be eurų netikrinamas pagal Sumos", ["--ataskaita", su_sumomis("sp-be-euru.md", sumos_pilnos,
                "| Ruduo | Meta | 1 | palik | 9 ÷ 210 = 4,29 % pirkimų | 2026-11-03 |\n"), "--irasas", irasas], 0, ["Rezultatas: tvarkoje"], ["Pirmas skaičius"])
        csv_be_sumu = ataskaita("csv-be-sumu.md", pradzia="# Savaitės reklamų peržiūra, 2026-10-19\n- Meta: `meta/kampanijos-2026-10-13-2026-10-19.csv`\n")
        tikrink("CSV minimas, bet nė viena suma neperskaičiuota", ["--ataskaita", csv_be_sumu, "--irasas", irasas], 3,
                ["Sumų eilučių, perskaičiuotų iš CSV: 0", "KLAIDA: ataskaitoje minimi kampanijų CSV failai, bet skyriuje „Sumos“ nė viena suma neperskaičiuota", "Rezultatas: taisyk"])
        tik_uzklausos = ataskaita("tik-uzklausos.md", pradzia="# Savaitės reklamų peržiūra, 2026-10-19\n- Užklausos: `uzklausos/2026-10-19-uzklausos.csv`\n")
        tikrink("Minimas tik užklausų CSV: sumų iš CSV nereikia", ["--ataskaita", tik_uzklausos, "--irasas", irasas], 0, ["Rezultatas: tvarkoje"], ["KLAIDA"])
        tikrink("Sumos su --kur", [os.path.join(d, "r/meta/kampanijos-2026-10-20-2026-10-26.csv"), "islaidos", "rezultatai", "--kur", "rezultato_tipas=purchase"], 0,
                ["Filtras: rezultato_tipas = purchase; sumuota 1 iš 2 duomenų eilučių", "islaidos: suma 100.00", "rezultatai: suma 9.00"])
        tikrink("Sumos be --kur sudeda visus tipus", [os.path.join(d, "r/meta/kampanijos-2026-10-20-2026-10-26.csv"), "rezultatai"], 0, ["rezultatai: suma 12.00"], ["Filtras"])
        tikrink("Blogas --kur", [k1, "Cost", "--kur", "Campaign"], 1, ["KLAIDA: --kur reikia"])
        skaiciavimai = [("112,00 € ÷ 9 = 12,44 €", None), ("112 ÷ 9 = 12,4", None), ("112 ÷ 9 = 12", None), ("112 ÷ 9 = 12,45", "12,44"),
                        ("9 ÷ 50 = 18 %", None), ("9 ÷ 50 = 17 %", "18 %"), ("1 244,50 € ÷ 10 = 124,45 €", None), ("70,00 / 4 = 17,50", None),
                        ("30,4 x 10 € = 304,00 €", None), ("2 * 10 = 21", "20"), ("5 ÷ 0 = 1", "dalyba iš nulio")]
        neteisingi = [(x, laukta, patikrink_skaiciavima(x)) for x, laukta in skaiciavimai
                      if not SKAICIAVIMAS.fullmatch(x) or patikrink_skaiciavima(x) != laukta]
        atvejai.append(("Skaičiavimai: kablelis, tūkstančiai, %, /, x, apvalinimas, dalyba iš nulio", not neteisingi, 0, "neteisingai: " + repr(neteisingi)))
        langeliai_eurais = [("130,00 €", True), ("1 244,50 €, sutampa", True), ("+80,00 €", True), ("18,00 €: ištrinta kampanija", True),
                            ("130 EUR", True), ("€ 130,00", True), ("9", False), ("+350 %", False), ("9 pirkimai, 112,00 €", False), ("nežinoma", False)]
        neteisingi = [(x, laukta) for x, laukta in langeliai_eurais if eurais(x) != laukta]
        atvejai.append(("Sumos eurais: tik skaičius su € ar EUR, ne pirkimai ar procentai", not neteisingi, 0, "neteisingai: " + repr(neteisingi)))

        # Visas atnaujintas 104-08 pavyzdys su abiem jo CSV failais.
        for katalogas in ("pv/ataskaitos", "pv/meta", "pv/google"):
            os.makedirs(os.path.join(d, katalogas), exist_ok=True)
        failas("pv/meta/kampanijos-2026-10-20-2026-10-26.csv", 'kampanijos_id,kampanija,busena,tikslas,islaidos,parodymai,paspaudimai,rezultatai,rezultato_tipas\n000000000000002,2026-10-veido-kremai,ACTIVE,OUTCOME_SALES,112.00,14000,210,9,Purchase\n')
        failas("pv/google/kampanijos-2026-10-20-2026-10-26.csv", 'Campaign report\nOctober 20, 2026 - October 26, 2026\nCampaign,Campaign ID,Clicks,Cost,Conversions\n2026-10-naturali-kosmetika,000000000000003,140,70.00,4.00\nTotal: Account,,140,70.00,4.00\n')
        pavyzdys = (
            'Pavyzdys. Parduotuvė išgalvota, skaičiai netikri.\n'
            '\n'
            'Taip atrodo ataskaita `marketingas/reklamos/ataskaitos/2026-10-27-savaite.md` po patikros, o apačioje eilutė, kurią užduotis įrašo į `context/jungtys.md`. Patikra skyriaus „Sumos“ skaičius perskaičiuoja iš kampanijų failų. Jų pavyzdžiai yra šalia: `104-08-meta-kampanijos.csv` ir `104-08-google-kampanijos.csv`. Tavo aplanke jie vadinasi `marketingas/reklamos/meta/kampanijos-2026-10-20-2026-10-26.csv` ir `marketingas/reklamos/google/kampanijos-2026-10-20-2026-10-26.csv`.\n'
            '\n'
            '# Savaitės reklamų peržiūra, 2026-10-27\n'
            '\n'
            '- Laikotarpis: nuo 2026-10-20 iki 2026-10-26. Ankstesnis: nuo 2026-10-13 iki 2026-10-19, kai kampanijos dar neveikė, todėl šį kartą palyginti nėra su kuo.\n'
            '- Paskyros: Meta act_00001 ir Google Ads 000-000-0001, abi eurais ir Vilniaus laiku. Sumos be PVM: verslo paskyrai Meta ir Google PVM neprideda.\n'
            '- Tikslinė kaina už pirkėją (CPA): 11,20 € be PVM, savininko patvirtinta (`marketingas/reklamu-biblija.md` 1 skyrius). Tai 70 % užsakymo maržos, kuri yra 16,00 €.\n'
            '\n'
            '## Kas prijungta\n'
            '\n'
            '- Meta: oficiali Meta jungtis (MCP), tik skaitymo įrankiai.\n'
            '- Google Ads: kampanijų ir paieškos terminų CSV už šią savaitę, atsisiuntei pats. Ankstesnės savaitės failų nėra, nes kampanija dar neveikė.\n'
            '- Užklausos: netaikoma, nes parduotuvė renka pirkimus, o Meta užklausų formų nenaudoja.\n'
            '- Meta teisė: Read, savininko žodis, 2026-10-27. Ads MCP taisyklės: užblokuota, savininko žodis, 2026-10-27.\n'
            '\n'
            '## Sumos\n'
            '\n'
            '| Kas | Šaltinis | Šis laikotarpis | Ankstesnis | Pokytis |\n'
            '|---|---|---|---|---|\n'
            '| Meta paskyros išlaidos | `ads_get_ad_entities`, paskyra act_00001, vienas kvietimas | 112,00 € | 0,00 € | netaikoma |\n'
            '| Meta kampanijų eilučių suma | `meta/kampanijos-2026-10-20-2026-10-26.csv`, stulpelis `islaidos` | 112,00 € | 0,00 € | netaikoma |\n'
            '| Skirtumas | paskyros suma atėmus eilučių sumą | 0,00 €: paskyroje viena kampanija, postų neiškėlei | 0,00 € | netaikoma |\n'
            '| Meta pirkimai | tas pats failas, stulpelis `rezultatai`, tipas `Purchase` | 9 | 0 | netaikoma |\n'
            '| Google Ads eilučių suma | `google/kampanijos-2026-10-20-2026-10-26.csv`, stulpelis `Cost` | 70,00 € | 0,00 € | netaikoma |\n'
            '| Google Ads failo suma | tas pats failas, eilutė `Total: Account` | 70,00 €, sutampa | 0,00 € | netaikoma |\n'
            '| Google Ads užsakymai | tas pats failas, stulpelis `Conversions` | 4 | 0 | netaikoma |\n'
            '| Užklausos | netaikoma | netaikoma | netaikoma | netaikoma |\n'
            '\n'
            'Eilučių sumos iš komandos:\n'
            '\n'
            '```\n'
            '$ python3 .claude/skills/media-buyer/scripts/sumos.py marketingas/reklamos/meta/kampanijos-2026-10-20-2026-10-26.csv islaidos parodymai paspaudimai\n'
            'Antraštė: 1 eilutė; duomenų eilučių: 1; suvestinės eilučių: 0; praleista eilučių be lentelės: 0\n'
            'islaidos: suma 112.00; tuščių ar „--“ langelių: 0\n'
            'parodymai: suma 14000.00; tuščių ar „--“ langelių: 0\n'
            'paspaudimai: suma 210.00; tuščių ar „--“ langelių: 0\n'
            '$ python3 .claude/skills/media-buyer/scripts/sumos.py marketingas/reklamos/meta/kampanijos-2026-10-20-2026-10-26.csv rezultatai --kur rezultato_tipas=Purchase\n'
            'Antraštė: 1 eilutė; duomenų eilučių: 1; suvestinės eilučių: 0; praleista eilučių be lentelės: 0\n'
            'Filtras: rezultato_tipas = Purchase; sumuota 1 iš 1 duomenų eilučių; suvestinės nelyginamos\n'
            'rezultatai: suma 9.00; tuščių ar „--“ langelių: 0\n'
            '$ python3 .claude/skills/media-buyer/scripts/sumos.py marketingas/reklamos/google/kampanijos-2026-10-20-2026-10-26.csv "Cost" "Conversions"\n'
            'Antraštė: 3 eilutė; duomenų eilučių: 1; suvestinės eilučių: 1; praleista eilučių be lentelės: 0\n'
            'Cost: suma 70.00; tuščių ar „--“ langelių: 0\n'
            '  suvestinė „Total: Account“: 70.00; sutampa: taip\n'
            'Conversions: suma 4.00; tuščių ar „--“ langelių: 0\n'
            '  suvestinė „Total: Account“: 4.00; sutampa: taip\n'
            '```\n'
            '\n'
            '## Įrodymų lentelė\n'
            '\n'
            '| Nr. | Ką tikrinam | Būsena | Ką matėm | Šaltinis |\n'
            '|---|---|---|---|---|\n'
            '| 1 | Ar kas nors stabdo rodymą | gerai | 0 klaidų | `ads_get_errors`, paskyra act_00001, 2026-10-27 |\n'
            '| 2 | Ar Meta mato neįprastų pokyčių | gerai | 0 įspėjimų | `ads_insights_anomaly_signal`, kampanija 000000000000002, nuo 2026-10-20 iki 2026-10-26 |\n'
            '| 3 | Kaip keičiasi rezultatai | nežinoma | tik 7 dienos duomenų, o tendencijai reikia kelių savaičių | `ads_insights_performance_trend`, kampanija 000000000000002 |\n'
            '| 4 | Meta optimizavimo balas | nežinoma | įrankis grąžino tuščią atsakymą | `ads_get_opportunity_score`, paskyra act_00001, 2026-10-27 |\n'
            '| 5 | Ar kas nors keitė kampaniją | gerai | įjungta 2026-10-20, po to pakeitimų nebuvo | `ads_account_get_activity_logs`, paskyra act_00001, nuo 2026-10-13 iki 2026-10-26 |\n'
            '| 6 | Ar pikselis siunčia pirkimus | gerai | `Purchase` įvykiai yra kiekvieną dieną, kokybės įrankis įspėjimų neparodė | `ads_get_dataset_stats` ir `ads_get_dataset_quality`, pikselis 000000000000001, nuo 2026-10-20 iki 2026-10-26 |\n'
            '| 7 | Ar nuorodų žymos (UTM) teisingos | gerai | `utm_source=facebook`, `utm_medium=paid_social`, `utm_campaign=2026-10-veido-kremai`, kaip biblijos 10 skyriuje | `ads_get_creatives`, kampanija 000000000000002 |\n'
            '| 8 | Ar pirkimų pakanka, kad Meta išmoktų | problema | 9 pirkimai per 7 dienas, o Meta rašo, kad reikia apie 50 per savaitę | `ads_get_ad_entities`, kampanija 000000000000002, nuo 2026-10-20 iki 2026-10-26 |\n'
            '| 9 | Ar Google Ads konversija skaičiuojama | gerai | Konversija `Primary` patvirtinta. | `context/jungtys.md` 104-11, 2026-10-09; `Primary` iš 104-12 aprašo `marketingas/reklamos/2026-10-20-google-paieska.md` |\n'
            '| 10 | Ar Google Analytics mato svetainės lankymus | gerai | 104-10 padaryta | `context/jungtys.md` 104-10, 2026-10-07 |\n'
            '\n'
            'Google užsakymas importuotas iš Google Analytics įvykio `purchase`. Eilutėse `104-11` ir `104-10` įrašyta `padaryta`. Konversiją pats pažymėjai kaip pagrindinę (`Primary`), kai ruošėm paieškos kampaniją. Tai įrašyta 104-12 aprašo faile.\n'
            '\n'
            '## Sprendimai\n'
            '\n'
            '| Kampanija | Platforma | ID | Verdiktas | Kodėl | Ko trūksta ir kada žiūrim vėl |\n'
            '|---|---|---|---|---|---|\n'
            '| `2026-10-veido-kremai` | Meta | 000000000000002 | palik | 112,00 € ÷ 9 = 12,44 € už pirkimą: daugiau už 11,20 € tikslą, bet mažiau už 16,00 € maržą, todėl pirkimas vis dar uždirba | Kad Meta išmoktų, reikia apie 50 pirkimų per savaitę: 50 × 11,20 € = 560,00 €, o turim 9. Žiūrim 2026-11-03, kitą dieną po paskutinės kampanijos dienos |\n'
            '| `2026-10-naturali-kosmetika` | Google Ads | 000000000000003 | palik | 70,00 € ÷ 4 = 17,50 € už užsakymą: daugiau už 16,00 € maržą, todėl kol kas užsakymas neuždirba. Bet iš 4 užsakymų spręsti per anksti. Kampanija veikia nuo 2026-10-21, tai 6 dienos po 10 €, o atskirą dieną Google gali išleisti iki 2 kartų daugiau, todėl 70 € vietoj 60 € nėra klaida | Daugiau užsakymų. Žiūrim 2026-11-03: jei kaina už užsakymą vis dar bus virš 16,00 €, pradėsim nuo paieškos terminų |\n'
            '\n'
            '## Siūlomi neigiami raktiniai žodžiai\n'
            '\n'
            'Šią savaitę nesiūlau nė vieno. `sumos.py --be-rezultato` rado paieškos terminų, kurie išleido pinigų, bet užsakymo neatnešė. Visi jie apie tavo prekes, ir nė vienas neišleido daugiau nei 11,20 € tikslinės kainos, todėl pažymėjau juos „stebėti“, ne „neigiamas“.\n'
            '\n'
            '## Užklausos\n'
            '\n'
            'Netaikoma: Meta užklausų formų nenaudoji.\n'
            '\n'
            '## Pasiūlymai savininkui\n'
            '\n'
            'Pasiūlymas savininkui, ne veiksmas: pritaikai pats\n'
            '\n'
            '- Meta paskyra act_00001, kampanija 000000000000002: dienos biudžetas dabar 16 €, siūlau palikti 16 € ir iki 2026-11-02 nekeisti nei biudžeto, nei reklamos, nei auditorijos, nes Meta po didelio pakeitimo mokosi iš naujo. Kitą savaitę `ads_account_get_activity_logs` parodys, ar pakeitimų nebuvo.\n'
            '\n'
            '## Iškviesti įrankiai\n'
            '\n'
            '- mcp__meta-ads__ads_account_get_activity_logs\n'
            '- mcp__meta-ads__ads_get_ad_accounts\n'
            '- mcp__meta-ads__ads_get_ad_entities\n'
            '- mcp__meta-ads__ads_get_creatives\n'
            '- mcp__meta-ads__ads_get_dataset_quality\n'
            '- mcp__meta-ads__ads_get_dataset_stats\n'
            '- mcp__meta-ads__ads_get_errors\n'
            '- mcp__meta-ads__ads_get_opportunity_score\n'
            '- mcp__meta-ads__ads_insights_anomaly_signal\n'
            '- mcp__meta-ads__ads_insights_performance_trend\n'
            '\n'
            '## Eilutė faile `context/jungtys.md`\n'
            '\n'
            '| Užduotis | Būsena | Data | Kaip patikrinta | ID ir nuorodos |\n'
            '|---|---|---|---|---|\n'
            '| 104-08 Reklamų peržiūra | padaryta | 2026-10-27 | Meta per MCP, Google 2 CSV, užklausų nėra; 10 įrodymų eilučių, patikra tvarkoje; rašymo įrankių įraše 0; Google sumos sutapo | act_00001; marketingas/reklamos/ataskaitos/2026-10-27-savaite.md; Meta teisė: Read, savininko žodis, 2026-10-27 |\n'
        )
        ap = failas("pv/ataskaitos/2026-10-27-savaite.md", pavyzdys)
        tikrink("Visas atnaujintas 104-08 pavyzdys", ["--ataskaita", ap, "--irasas", irasas], 0,
                ["Sumų eilučių, perskaičiuotų iš CSV: 5", "Rezultatas: tvarkoje"], ["KLAIDA"])

        pv_e13 = pavyzdys.replace("tipas `Purchase` | 9 | 0 |", "tipas `Purchase` | 9 € | 0 |").replace("112,00 € ÷ 9 = 12,44 €", "9 € ÷ 3 = 3 €")
        pv_e14 = pavyzdys.replace("tipas `Purchase` | 9 | 0 |", "tipas `Purchase` | 9 EUR | 0 |").replace("112,00 € ÷ 9 = 12,44 €", "9 EUR ÷ 3 = 3 EUR")
        pv_e18 = pavyzdys.replace("stulpelis `Conversions` | 4 | 0 |", "stulpelis `Conversions` | 4 € | 0 |").replace("70,00 € ÷ 4 = 17,50 €", "4 € ÷ 2 = 2 €")
        for pav, tekstas, eilute in (("E13", pv_e13, "Meta pirkimai"), ("E14", pv_e14, "Meta pirkimai"), ("E18", pv_e18, "Google Ads užsakymai")):
            ap = failas("pv/ataskaitos/c8-" + pav + ".md", tekstas)
            tikrink("C8 tikslus " + pav, ["--ataskaita", ap, "--irasas", irasas], 3,
                    ["Sumos eilutė „" + eilute + "“: čia kiekis", "Rezultatas: taisyk"])
        # Perimtas kiekio stulpelis išlieka kiekiu ir po nesusijusios eilutės.
        lang = [["Kas", "Šaltinis", "Šis laikotarpis", "Ankstesnis", "Pokytis"],
                ["Meta kiekis", "`meta/kiekiai-2026-10-20-2026-10-26.csv`, stulpelis `rezultatai`", "9", "0", "9"],
                ["Meta kita", "įrankis", "8", "0", "8"],
                ["Meta kiekis vėl", "tas pats failas", "9 €", "0", "9"]]
        klaidos = []
        rez_ = tikrink_sumas(lang, os.path.join(d, "r/ataskaitos/kiekiai.md"), lambda sar, zin: sar.append(zin), klaidos, [])
        atvejai.append(("Perimtas kiekio stulpelis po kitos eilutės", not rez_["vertes"] and not rez_["failai"]
                        and any("Sumos eilutė „Meta kiekis vėl“: čia kiekis" in x for x in klaidos), 0, repr(rez_) + repr(klaidos)))
        for st in ("islaidos", "pajamos"):
            failas("r/meta/pinigai-2026-10-20-2026-10-26.csv", "kampanija," + st + "\nRuduo,9\n")
            for valiuta in ("€", "EUR"):
                lang = [["Kas", "Šaltinis", "Šis laikotarpis", "Ankstesnis", "Pokytis"],
                        ["Meta pinigai", "`meta/pinigai-2026-10-20-2026-10-26.csv`, stulpelis `" + st + "`", "9 " + valiuta, "0", "9"]]
                klaidos = []
                rez_ = tikrink_sumas(lang, os.path.join(d, "r/ataskaitos/pinigai.md"), lambda sar, zin: sar.append(zin), klaidos, [])
                atvejai.append(("Pinigų stulpelis " + st + ", " + valiuta, rez_["vertes"] == {"meta": [Decimal(9)]}
                                and len(rez_["failai"].get("meta", [])) == 1 and not klaidos, 0, repr(rez_) + repr(klaidos)))

        # 12e. Sesijos įrašas tik šio aplanko: kito projekto įrašas neskaitomas niekada.
        buvo_cfg, buvo_cwd = os.environ.get("CLAUDE_CONFIG_DIR"), os.getcwd()
        darbas = os.path.join(d, "Mano asistentas")
        os.makedirs(darbas)
        os.makedirs(os.path.join(d, "cfg", "projects", "-kitas-projektas"))
        with open(os.path.join(d, "cfg", "projects", "-kitas-projektas", "svetimas.jsonl"), "w", encoding="utf-8") as f:
            f.write(json.dumps({"timestamp": "t", "message": {"content": [{"type": "tool_use", "name": "mcp__meta-ads__ads_update_entity"}]}}) + "\n")
        try:
            os.environ["CLAUDE_CONFIG_DIR"] = os.path.join(d, "cfg")
            os.chdir(darbas)
            tikrink("Įrašo nėra: NEPATIKRINTA, kito projekto neskaito", ["--ataskaita", a1], 4,
                    ["Rašymo įrankių įraše: NEPATIKRINTA, šio aplanko sesijos įrašo nerasta", "kitų aplankų įrašų neskaitau", "Rezultatas: nepatikrinta"],
                    ["svetimas", "update_entity", "Rezultatas: tvarkoje"])
            tikrink("Įrašo nėra ir ataskaita bloga: taisyk", ["--ataskaita", a3], 3, ["NEPATIKRINTA", "Rezultatas: taisyk"], ["svetimas"])
            tikrink("--irankiai be įrašo kito projekto neskaito", ["--irankiai"], 1, ["NEPATIKRINTA", "iš atminties, ne iš įrašo"], ["svetimas", "update_entity"])
            savas = os.path.join(d, "cfg", "projects", re.sub(r"[^A-Za-z0-9]", "-", os.getcwd()))
            os.makedirs(savas)
            with open(os.path.join(savas, "sesija.jsonl"), "w", encoding="utf-8") as f:
                f.write(json.dumps({"timestamp": "t", "message": {"content": [{"type": "tool_use", "name": "mcp__meta-ads__ads_get_errors"}]}}) + "\n")
            tikrink("Šio aplanko įrašas randamas", ["--ataskaita", a1, "--meta-mcp"], 0, ["sesija.jsonl (šio aplanko)", "Rašymo įrankių įraše: 0", "Rezultatas: tvarkoje"], ["svetimas"])
        finally:
            os.chdir(buvo_cwd)
            if buvo_cfg is None:
                os.environ.pop("CLAUDE_CONFIG_DIR", None)
            else:
                os.environ["CLAUDE_CONFIG_DIR"] = buvo_cfg

        # 13. Argumentai.
        tikrink("Nežinomas režimas", ["--kitas", k1], 1, ["KLAIDA"])
        tikrink("Bloga laikotarpio data", ["--uzklausos", k12, "created_time", "--laikotarpis", "2026-13-01", "2026-10-18"], 1, ["KLAIDA: Netinkama data"])

    blogi = [a for a in atvejai if not a[1]]
    for pav, gerai, kodas, isv in atvejai:
        print(("gerai   " if gerai else "KLAIDA  ") + pav)
        if not gerai:
            print("        kodas " + str(kodas) + "; išvestis: " + isv.replace("\n", " / ")[:600])
    print(f"Savitikra: {len(atvejai) - len(blogi)} iš {len(atvejai)}")
    return 0 if not blogi else 1


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.exit(main(sys.argv[1:]))
