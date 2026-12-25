Vežba 4: pitanja
1. Kojim redom je dbt pokrenuo modele u koraku 4A2? Zašto baš tim?

U dbt-u je pokrenuto sledećim redosledom:
- refined_dostave
- fact_dostave
- agg_kasnjenje_po_regionu
- fact_dnevne_dostave_po_sluzbi

Zato što je tako definisano pomoću ref() parametara. Takodje, poslednja 2 modela nisu medjusobno zavisna.


2. Šta je drugačije u Details za za fact_dnevne_dostave_po_sluzbi u prvom i drugom run-u?

U prvom run-u (full-refresh) tabela se kreira iznova, dok se kod drugog (običnog run-a bez full refresh) koristi inkremental, što znači da se model azurira sa podacima od 3-ćeg dana bez potpunog kreiranja ispočetka.

3. Zašto >=, a ne> ? Šta bi se desilo bez unique_key?

Koristimo >= umesto > da bismo uključili i zapise sa poslednjim obrađenim datumom, dok unique_key omogućava ažuriranje postojećih zapisa bez stvaranja duplikata.

4. Zašto je agg_kasnjenje_po_regionu
 view, iako dbt_project.yml  kaže table?

Model agg_kasnjenje_po_regionu je view zato što je u samom modelu eksplicitno podešeno materialized='view', što ima prednost nad podrazumevanim podešavanjem table iz dbt_project.yml.

Pogledajte svoj kod:

1. Koliko puta ste napisali / 60? Od sutra sati na dve decimale: na koliko mesta
menjate?

Da bi dobila sate na dve decimale, potrebno je u dim_kurirska_sluzba.sql da promenim round sa 1 na 2 pa bi kod izgledao (obecano_vreme_min /60, 2).

Menjam ga na 3 mesta tj na 3 upita:
- dim_kurirska_sluzba.sql
- agg_kasnjenje_po_regionu.sql
- fact_dnevne_dostave_po_sluzbi.sql

2. Stigne nov način plaćanja, 
'4'. Šta sve dopisujete u 
agg_kasnjenje_po_regionu?

Dodala bih sledeću liniju koda u agg_kasnjenje_po_regionu:

sum(CASE WHEN f.payment_type = '4' THEN 1 ELSE 0 END) AS placanje_4,

3. Prag postane 30 minuta umesto 60: koliko mesta u modelu menjate?

Menjam prag na jednom mestu u modelu agg_kasnjenje_po_regionu, sa 60 na 30 minuta, i prilagođavam naziv kolone, pa bi onda taj deo koda izgledao:
sum(CASE WHEN f.trajanje_min > 30 THEN 1 ELSE 0 END) AS duze_od_30_min