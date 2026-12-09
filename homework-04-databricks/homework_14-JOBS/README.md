## Opis job-a

Job se sastoji od 5 Python skripti i 1 SQL upita, organizovanih u 6 taskova
sa sledecim zavisnostima:

1. **Priprema šeme** - prvi korak, kreira semu `workspace.jobs_domaci`
   (svi ostali taskovi zavise od ovoga).
2. **Ucitavanje podataka** - dva taska idu PARALELNO jer ne zavise jedan
   od drugog: ucitavanje podataka o dostavama i ucitavanje sifarnika kurira.
3. **Statistika** - SQL upit koji pravi agregaciju nad podacima o dostavama
   (broj dostava, ukupna zarada, prosecna cena po gradu). Zavisi samo od
   tabele dostave.
4. **Izvestaj kurira** - Python skripta koja spaja (JOIN) tabele dostave i
   kuriri i pravi izvestaj po kuriru (broj dostava, ukupna zarada). Zavisi
   od OBE ulazne tabele, pa taskovi "statistika" i "izvestaj kurira" idu
   paralelno (oba se oslanjaju na vec ucitane podatke, ali ne jedan na
   drugog).
5. **Provera podataka** - poslednji korak, proverava (COUNT) da su podaci
   upisani u sve 4 tabele. Namerno zavisi SAMO od "statistika" i "izvestaj
   kurira" (ne direktno od "dostave"/"kuriri"), jer su promene iz tih
   tabela vec vidljive kaskadno kroz zavisnosti - dodavanje jos dve
   direktne veze bi samo zakomplikovalo graf bez ikakve prakticne koristi.

Raspored: job je zakazan da se pokrece svakog dana u 7h ujutru, po
vremenskoj zoni Europe/Belgrade.

## Screenshot 1 - Graf zavisnosti job-a
![Graf zavisnosti](screenshots/4.1.1_grafički_prikaz_uspesno_izvrsenog_joba.png)

## Screenshot 2 - Uspesno izvrsavanje
![Uspesno izvrsavanje](screenshots/4.1.2_Pregled_uspesno_izvrsenih_taskova_joba.png)

## Screenshot 3 - Raspored izvrsavanja
![Raspored](screenshots/4.1.3_Schedule_joba.png)

## Screenshot 4 - Tabele u workspace.jobs_domaci
![Tabele](screenshots/4.1.4_Screenshot_tabela.png)