# Iš kur skaičiai ir kokių failų prašyti

Abiem keliais tik skaitoma. Jei aplinkos failas `references/mano-paskyros.md` yra, jo šaltiniai eina pirmi.

## Skaitymo jungtis

- **Meta.** Oficialus Meta reklamų MCP, tik skaitymo įrankiai: `ads_get_ad_accounts` valiutai ir laiko juostai, `ads_get_ad_entities` išlaidoms, parodymams, paspaudimams ir rezultatams pagal kampaniją, rinkinį ir reklamą, `ads_insights_performance_trend` ir `ads_insights_anomaly_signal` tendencijoms, `ads_get_errors` rodymą stabdančioms klaidoms, `ads_get_dataset_stats` ir `ads_get_dataset_quality` pikseliui, `ads_account_get_activity_logs` pakeitimams. Įrankių sąrašas ir ko nekviesti: `meta-mcp-irankiai.md`. Jei prijungtas kitas Meta serveris, naudok tik aiškiai skaitančius įrankius, o abejodamas nekviesk.
- **„Google Ads“.** Oficiali „Google Ads“ jungtis gali tik skaityti, jei jos nustatymuose rašymas išjungtas. Iš jos imk tuos pačius laukus, kaip iš eksportų žemiau. Ar jungtis sukonfigūruota tik skaityti, sužinai iš savininko arba jos nustatymų failo; nežinai, skaityk tik ataskaitas ir nieko nesiūlyk taikyti per ją.
- Jei įrankis grąžina, kad duomenų nėra, bet priežasties nepaaiškina, rašyk „priežastis nežinoma“. Iš kitų šaltinių numanomą priežastį vadink prielaida.
- Jungčių su puslapiavimu (`paging.next`) rezultatus seki iki galo: kitaip eilučių sąrašas tylomis apkarpomas.

## Eksportai: ką prašyti atsisiųsti

Failų vardai su laikotarpiu, pavyzdžiui, `google-kampanijos-2026-11-23-2026-11-29.csv`. Pirma perskaityk antraštę: `python3 scripts/sumos.py --antraste <failas>` ir pasakyk savininkui, kuris stulpelis į kurį lauką eina.

| Platforma | Ataskaita | Stulpeliai | Kam |
|---|---|---|---|
| Meta | Ads Manager, `Campaigns`, `Export`, CSV | `Campaign name`, `Campaign delivery`, `Attribution setting`, `Result type`, `Results`, `Amount spent`, `Impressions`, `Reach`, `Link clicks`, `Landing page views` | verdiktas, požymis, kad nuoroda gali neveikti |
| „Google Ads“ | `Campaigns` | `Campaign`, `Campaign status`, `Budget`, `Currency code`, `Impr.`, `Clicks`, `Cost`, `Conversions`, `Search impr. share`, `Search lost IS (budget)`, `Search lost IS (rank)` | verdiktas, 2 patikra |
| „Google Ads“ | `Goals`, `Conversions`, `Summary` | `Conversion action`, `Action optimization` (`Primary` ar `Secondary`), `Source`, `Status`, `Count`, `Conversions` | 1 patikra |
| „Google Ads“ | `Change history` | `Date & time`, `User`, `Campaign`, `Ad group`, `Changes` | 3 patikra |
| „Google Ads“ | `Search terms` | `Search term`, `Match type`, `Campaign`, `Ad group`, `Cost`, `Clicks`, `Conversions` | paieškos terminai |
| „Google Ads“ | `Ads` | `Final URL`, `Ad status`, `Approval status`, `Policy details` | neveikianti nuoroda, taisyklių pažeidimas |
| Savininkas | užklausų ar užsakymų suvestinė | kanalas, kampanija, užklausos, tinkamos, sutartys arba užsakymai ir suma | verdiktas pagal tinkamą rezultatą |

- Mygtukų vardai lange gali skirtis nuo užrašytų. Jei savininkas neranda, paprašyk ekrano nuotraukos ir vesk pagal ją.
- Jei trūksta stulpelio, susijusi patikra yra `nežinoma`, o savininkui pasakai tikslų ataskaitos ir stulpelio vardą.
- Platformos eksportas yra platformos skaičiai. Užklausų ir klientų skaičius imk iš savininko suvestinės, ne iš platformos.

## Užklausų failai su asmens duomenimis

Iš savininko CSV ar apskaitos imi tik kiekius ir sumas. Tokį failą skaitai tik `scripts/sumos.py --antraste` ir `--uzklausos`, niekada Read įrankiu, `cat` ar `head`. Failą su klientų asmens duomenimis laikyk aplanke, kurio nėra `git` istorijoje: patikrink `git check-ignore` prieš įdėdamas failą.

## Skriptas `scripts/sumos.py`

Tik Python standartinė biblioteka, failus tik skaito. Sudeda CSV stulpelius ir palygina su failo suvestinės eilutėmis, randa paieškos terminus su išlaidomis be rezultato ir suskaičiuoja užklausas pagal savaitę, formą ir laikotarpį, nespausdindamas jų langelių. `--kur <stulpelis>=<reikšmė>` sumuoja tik tas eilutes. Prieš pirmą naudojimą paleisk `python3 scripts/sumos.py --savitikra` (Windows kompiuteryje `py` arba `python`): paskutinėje eilutėje abu skaičiai turi sutapti.
