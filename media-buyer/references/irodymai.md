# Įrodymai, palyginimas ir kas šiam verslui apsimoka

Skaityk prieš rašydamas verdiktą. Tai darbo būdas, ne platformų normos.

## 1. Įrodymų lentelė

Kiekvienas teiginys apie paskyrą, kampaniją, žymą ar pikselį yra vienos lentelės eilutė:

| Nr. | Ką tikrinam | Būsena | Ką matėm | Šaltinis |
|---|---|---|---|---|
| 1 | Ar kas nors stabdo rodymą | gerai | 0 klaidų | `ads_get_errors`, paskyra `act_<id>`, 2026-10-19 |
| 2 | Ar pikselis siunčia „Lead“ | nežinoma | kodas puslapyje yra, bet įvykių nematėm | puslapio kodas `https://<domenas>/kontaktai` |
| 3 | Ar „Google Ads“ konversijos skaičiuojamos | problema | „Skambutis“ yra `Primary`, būsena `Unverified` | `google-konversiju-veiksmai.csv`, stulpelis `Status` |

- **Būsenos tik keturios:** `gerai`, `problema`, `nežinoma`, `netaikoma`.
- **Kiekviena eilutė turi šaltinį:** įrankio vardą ir objekto ID su laikotarpiu arba failą ir stulpelį. Eilutė be šaltinio negali būti `gerai` ar `problema`: ji yra `nežinoma`.
- **Trūkstamas eksportas ar stulpelis yra `nežinoma`, ne nulis.** Patvirtintas dvigubai skaičiuojamas įvykis yra `problema`.
- **Žyma ar pikselis yra `gerai` tik su įrodymu:** Tag Assistant rezultatu, kurį savininkas pats parodė ar parašė; naršyklės tinklo užklausa svetainėje (pavyzdžiui, `facebook.com/tr` su pikselio ID ar `googleadservices.com`); arba `ads_get_dataset_stats` įvykiais. Kodas puslapyje rodo, kad žyma įdėta, bet ne tai, kad ji siunčia įvykius. Konversijos pavadinimas ar ne nulinis skaičius irgi to neįrodo.
- **`netaikoma`** reiškia, kad šiam verslui patikra neturi prasmės, pavyzdžiui, pirkimų vertė paslaugų verslui, kuris renka užklausas. Parašyk kodėl.
- **Testui tikrų užklausų ar pirkimų nesiunti.**

## 2. Įrodymų aprėptis, ne balas

Po lentele rašai vieną eilutę: „Įrodymų aprėptis: X iš Y“, kur Y yra visos taikomos patikros, o X tos, kurios turi įrodymą (`gerai` arba `problema`). Išvardyk `nežinoma` eilutes ir kodėl `netaikoma` eilutės netaikomos. Tai rodo, kiek patikrinta, o ne kaip gerai veikia paskyra.

- **Jokio bendro „sveikatos balo“**, procentų ar žvaigždučių visai paskyrai. Meta `ads_get_opportunity_score` balą gali parodyti tik kaip Meta skaičių su šaltiniu, ne kaip savo įvertinimą. Jo rekomendacijų pats netaikai.
- **Jokio „prarastų“ ar „iššvaistytų“ pinigų įvertinimo.** Rašai tik tai, kas išleista, su šaltiniu, ir ką siūlai keisti. Kiek būtų sutaupyta, nespėji.

## 3. Ko nemaišyti

- **Valiutų, laikotarpių, priskyrimo langų, kampanijos tikslų ir konversijų rūšių.** Jei savininkas prašo perskaičiuoti valiutą, reikia kurso su šaltiniu ir data, o pradinės sumos lieka matomos. Vien pinigų perskaičiavimas rezultatų palyginamų nepadaro.
- **Platformų priskirtų konversijų nesudėk** į unikalių klientų skaičių. Meta ir Google gali priskirti sau tą patį žmogų. Išlaidas toje pačioje valiutoje sudėti galima.
- **Prekės ženklo ir bendrą paiešką** vertink atskirai: paieška su verslo vardu beveik visada pigesnė ir neparodo, ar reklama atveda naujų žmonių.
- **Užklausas, tinkamas užklausas ir klientus** laikyk atskirai. Parduotuvei atskirai užsakymus, grąžinimus ir gautus pinigus. Platformos „lead“ dar nėra patikrinta užklausa, o užsakymas dar nėra naujas klientas.
- **Meta „Reach“ nesumuojamas** per dienas ar kampanijas: imk suvestinės eilutę. Kaina už užklausą skaičiuojama tik iš kampanijų, kurios užklausų siekia.
- **Suvestinių eilučių** (`Total`, `Iš viso`) į sumą neįtrauk. Sumas perskaičiuok iš eilučių ir parašyk, ką išmetei.

## 4. Formulės ir vardikliai

Kiekvienai kainai parašyk vardiklį:

- CTR = paspaudimai ÷ parodymai; CPC = išlaidos ÷ paspaudimai.
- Kaina už užklausą = išlaidos ÷ užklausos; už tinkamą užklausą = išlaidos ÷ tinkamos užklausos; už klientą = išlaidos ÷ nauji klientai.
- ROAS = platformos priskirtos pajamos ÷ išlaidos. Tai ne pelnas, ir tik kai pajamos patvirtintos ir priskyrimas tas pats.
- Vardiklis 0: kaina „neskaičiuojama“, ne 0 ir ne begalybė. „Google Ads“ eksportas tokiu atveju dažnai rodo `0.00`: tai ne kaina.

Pavyzdys, kaip tas pats biudžetas duoda skirtingus matus: 120 € ÷ 12 užklausų = 10 € už užklausą; 120 € ÷ 3 tinkamų užklausų = 40 € už tinkamą užklausą. Tai skirtingi matai, ir verdiktas remiasi tolimesniu patikimu žingsniu.

## 5. Kas šiam verslui apsimoka

Pirma naudok savininko pasakytą tikslinę kainą už tinkamą užklausą, klientą ar pirkimą. Jei jos nėra, paprašyk trūkstamų duomenų ir tik tada skaičiuok scenarijų:

- **Pardavimai:** vidutinės grynosios pajamos iš užsakymo, atėmus prekę, pristatymą, mokėjimų mokesčius ir numatomus grąžinimus, parodo, kiek lieka reklamai ir pelnui. Neatmesk PVM ar kitų sumų, kol nežinai apskaitos pagrindo.
- **Užklausos:** kiek užklausų tampa klientais ir kiek iš vieno kliento lieka. Kai ši dalis patikima, tikslinė užklausos kaina lygi tikslinei kliento kainai, padaugintai iš užklausų virtimo klientais dalies.
- Pakartotinius pirkimus įtrauk tik su patikimais duomenimis ir sutartu atsipirkimo laikotarpiu.

CTR, rodymo dažnis ir ROAS yra diagnozės ženklai, ne išjungimo taisyklės. Tas pats ROAS skirtingos maržos verslams reiškia skirtingą rezultatą. Jei pelningumo duomenų nėra, nevadink kampanijos pelninga.

## 6. Palyginimas su ankstesniu laikotarpiu

- Kiekvienam svarbiam skaičiui rodyk šį laikotarpį, ankstesnį tokio pat ilgio laikotarpį su tomis pačiomis savaitės dienomis ir pokytį. Laikotarpius rašyk „nuo 2026-10-12 iki 2026-10-18“.
- Pažymėk, kas keitėsi tarp laikotarpių: biudžetas, reklamos kūriniai (vaizdas, video, tekstas), akcijos, tikslas, nuorodos. Imk tai iš pakeitimų istorijos ar savininko žodžio. Pokytis po pakeitimo dar neįrodo, kad jį sukėlė pakeitimas.
- Jei yra ankstesnės peržiūros failas, palygink: kurie pasiūlymai pritaikyti ir kas po jų pasikeitė.
- Įvertink pirkimo ar užklausos vėlavimą: paskutinės dienos dažnai dar nepilnos. Didesnis rodymo dažnis pats savaime neįrodo nuovargio.
- Kartotinės peržiūros išvadas rašai iš naujo iš to laikotarpio skaičių, praėjusių neperkeli.
