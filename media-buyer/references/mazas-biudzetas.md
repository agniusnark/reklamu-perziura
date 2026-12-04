# Mažas biudžetas ir pirma kampanija

Mažam verslui klaida kainuoja daugiau nei didelei paskyrai. Čia svarbiausia ne išnaudoti biudžetą, o greitai sužinoti, ar reklama apskritai atneša tinkamų užklausų. Visos ribos žemiau yra darbinės ribos, ne platformų taisyklės: savininkas gali jas pakeisti, o tu rašai, kuria remiesi.

## 1. Pirma nuspręsk, ar mokamai reklamai jau laikas

Siūlyk mokamą reklamą atidėti, jei trūksta bent vieno iš šių:

- yra vienas aiškus pasiūlymas su kaina ar kainos ribomis;
- yra puslapis ar forma, kurie tikrai atsidaro ir priima užklausą (savininkas tai išbandė pats);
- savininkas žino, kiek gali sumokėti už tinkamą užklausą ar klientą (`irodymai.md`, 5 skyrius);
- savininkas pasakė sumą, kurią sutinka prarasti, jei bandymas nepasiteisins.

Tada siūlai ne kampaniją, o tai, ko trūksta. Parašyk, kas tai padarys.

## 2. Vienas pasiūlymas, vienas kanalas, viena kampanija

- **Vienas kanalas pradžioje.** Žmonės jau ieško paslaugos: „Google Ads“ paieška. Paslaugą reikia parodyti: Meta. Kelis kanalus su mažu biudžetu siūlyk tik tada, kai kiekvienas atskirai gali pasiekti 3 skyriaus ribą.
- **Viena kampanija, ne kelios.** Kai dvi kampanijos dalijasi keliais eurais per dieną, nė viena nesurenka rezultatų sprendimui. Mažas kampanijas, kurios net kartu per 14 dienų nepasiekia ribos, siūlyk sujungti.
- **Tinkami rezultatai, ne paspaudimai.** Tikslas yra užklausa ar pirkimas, kurį savininkas gali patikrinti savo suvestinėje, ne paspaudimai ar peržiūros.

## 3. Įperkamas bandymas: ribos su vardikliais

Darbinė sprendimo riba ta pati, kaip SKILL.md 5 skyriuje: bent 7 dienos ir bent 5 rezultatai arba išleistos bent 3 tikslinės kainos. Iš to:

- **Bandymo suma** = norimas rezultatų skaičius × tikslinė kaina. Pavyzdys: 5 užklausos × 25 € = 125 €.
- **Dienos biudžetas** = bandymo suma ÷ dienų skaičius. Pavyzdys: 125 € ÷ 14 dienų = 8,93 € per dieną.
- **Nuostolio riba** = suma, kurią savininkas sutinka prarasti be nė vieno tinkamo rezultato. Ji neturi viršyti bandymo sumos. Kai išlaidos be tinkamo rezultato ją peržengia, tai stabdymo priežastis iš karto (SKILL.md 4 skyrius).
- Skaičiuok komanda, ne iš akies: `python3 -c "print(5 * 25, round(5 * 25 / 14, 2))"`.
- Jei suma per didelė, mažink rezultatų tikslą ar ilgink bandymą iki 28 dienų, bet pasakyk, kad sprendimas tada ateis vėliau. Rezultatų tikslo žemiau 3 nesiūlyk: iš tiek nieko nenuspręsi.

## 4. Ko neperimti

Internete dažnai siūlomos bendros taisyklės, pavyzdžiui, stabdyti, kai kaina viršija tikslą tam tikrą kartų skaičių, arba didinti biudžetą nustatytu procentu kas kelias dienas. Jų nenaudok: jos nežino šio verslo maržos, rezultato vėlavimo ir to, kiek savininkas gali prarasti. Verdiktas remiasi savininko tikslu, tinkamais rezultatais ir SKILL.md 4 ir 5 skyriais.

## 5. Pirmos kampanijos dienos biudžetas ir trukmė

Tai pasiūlymas: skaičių nusprendžia ir platformos lange įveda savininkas pats.

- **Pradžia yra tikslinė kaina už rezultatą.** Jei jos nėra, pirma apskaičiuok ją su savininku iš maržos (`irodymai.md`, 5 skyrius). Be jos biudžeto nesiūlyk, o pasakyk, ko trūksta.
- **Kiek rezultatų reikia.** Meta rašo, kad reklamų rinkinys mokymosi etapą paprastai baigia, kai per savaitę po paskutinio didelio pakeitimo surenka apie 50 rezultatų. Mažam verslui tai dažnai per brangu: pasakyk tai iš anksto. Rezultatų tikslą savininkas renkasi pats, skaičiai svyruos ilgiau, o iki 3 skyriaus ribos verdiktas bus „per mažai duomenų“.
- **Trukmė ir pabaigos data.** Pirmai reklamai nuo 7 iki 14 dienų. Paskutinę dieną skaičiuok komanda: `python3 -c "import datetime as d; print(d.date.fromisoformat('<pradžia>') + d.timedelta(<dienos> - 1))"`. Pradžios data rytojus ar vėlesnė, nebent savininkas nori šiandien.
- **Platforma kai kuriomis dienomis išleidžia daugiau už dienos biudžetą.** Meta rašo, kad geresnių progų dienomis gali išleisti iki 75 % daugiau už dienos biudžetą, bet per dieną ne daugiau kaip 175 % jo, o per savaitę, kuri baigiasi šeštadienio vidurnaktį, ne daugiau kaip 7 kartus jo: 10 € biudžetas atskirą dieną gali tapti 17,50 €, bet savaitė ne daugiau kaip 70 €. Google rašo, kad kampanija atskirą dieną gali išleisti iki dvigubo vidutinio dienos biudžeto, o per mėnesį ne daugiau kaip 30,4 karto jo. Meta paskyroje tikros lubos yra paskyros išlaidų limitas (`Account spending limit`), kurį nustato savininkas pats.
- **Kaip parodyti:** virš lentelės „Pasiūlymas savininkui, ne veiksmas: įvedi pats“, tada tikslinė kaina su šaltiniu, rezultatų tikslas, bandymo suma, nuostolio riba, dienų skaičius, dienos biudžetas, pradžios ir pabaigos data ir didžiausia galima vienos dienos išlaida.

Šaltiniai, tikrinta 2026-10-19: Meta, `About the learning phase`, https://www.facebook.com/business/help/112167992830700 (`This usually occurs after about 50 results in the week after the ad set's last significant edit`); Meta, `About daily budgets`, https://www.facebook.com/business/help/190490051321426 (`Meta may spend up to 75% over your daily budget`, `spending won't be more than 175% of your daily budget`, `spending won't be more than 7 times your daily budget`); Google Ads, https://support.google.com/google-ads/answer/2375423 (`might spend up to twice your average daily budget`, `no more than 30.4 times your average daily budget`).
