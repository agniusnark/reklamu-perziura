# Reklamų peržiūra

Claude Code įgūdis, kuris peržiūri Facebook, Instagram ir Google Ads reklamas ir kiekvienai kampanijai pasako „palik“, „keisk“ ar „stabdyk“, kartu su skaičiumi, kuriuo remiasi.

- **Saugu:** reklamų paskyrose nieko nekeičia. Duomenis skaito tik per jungtį, kuri neleidžia jų keisti, arba iš jūsų atsisiųsto CSV failo, o pakeitimus darote patys.
- **Be spėjimų:** sumas skaičiuoja skriptu, ne iš akies. Kai duomenų per mažai, taip ir pasako.
- **Mažam biudžetui:** padeda paruošti pirmą kampaniją ir pasako, kada mokamą reklamą geriau atidėti.

## Kaip įsidiegti

Nukopijuokite aplanką `media-buyer` į `~/.claude/skills/` ir paprašykite Claude Code: „peržiūrėk reklamas“.

Sumų skriptui reikia tik Python 3. Patikra: `python3 media-buyer/scripts/sumos.py --savitikra`.

## Autorius

Agnius Narkevičius. Diegiu AI asistentus Lietuvos įmonėms: [eagentas.lt](https://eagentas.lt).

Licencija: MIT.
