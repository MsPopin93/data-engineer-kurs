# Odgovori: Ivana Popin

## Posle prvog dana
raw.prodaja: 3571
raw.kupci: 5030
raw.proizvodi: 60
refined.prodaja: 3538
refined.kupci: 5030 
refined.proizvodi: 60 

## Drugi dan
MERGE kupaca, ubačeno: 30
MERGE kupaca, ažurirano: 40

## Posle svih pokretanja joba
raw.prodaja: 22948
raw.kupci: 5380
raw.proizvodi: 65

refined.prodaja: 22735
refined.kupci: 5180
refined.proizvodi: 65
refined.kupci sa telefon = null: 109
tabele modela, ime i broj redova, svaka u svom redu ispod ovog:

workspace.projekat_modeled.dim_datum:	6
workspace.projekat_modeled.dim_prodavnica:	11
workspace.projekat_modeled.dim_kupac:	5181
workspace.projekat_modeled.dim_proizvod:	66
workspace.projekat_modeled.fact_prodaja:	22735

## Zadatak 7
A. prodavnica sa najvećim prihodom i iznos: ('Market Plus Online', 4410648.940000021)
A. broj akcija u sporom kodu: 12
A. broj akcija u vašem kodu: 1
A. šta je bilo sporo i šta ste promenili: Spori kod uradi jedan collect() za spisak prodavnica, pa posle za SVAKU prodavnicu posebno filtrira celu tabelu i radi agg().collect() - 1 + 11 = 12 akcija, od kojih 11 ponavlja (gotovo) isti posao. Brzi kod radi jedno grupisanje za sve prodavnice odjednom: 1 akcija.

B. broj računa preko 10.000: 340
B. broj akcija u sporom kodu: 1
B. broj akcija u vašem kodu: 1
B. šta je bilo sporo i šta ste promenili: Spori kod ima samo jednu akciju (collect()), ali ona prenese SVE stavke računa na drajver i tamo ih u Python petlji sabira po računu - sporo i rizično za memoriju drajvera čim podataka ima više. Brzi kod radi sabiranje po računu i brojanje na klasteru, na drajver se vrati samo jedan broj: 1 akcija, ali bez prenosa svih redova.

C. kategorija sa najvećim prihodom, iznos i udeo: kozmetika,	4588879.350000013,	15.53%
C. broj akcija u sporom kodu: 3
C. broj akcija u vašem kodu: 1
C. šta je bilo sporo i šta ste promenili: Spori kod ima 3 akcije: count() (koji nikom ne treba), agg().collect() za ukupan prihod i display() za tabelu po kategoriji. Male proizvodi tabela se i ne broadcast-uje eksplicitno. Brzi kod izbacuje nepotrebni count(), radi broadcast join (proizvodi je mala tabela) i ukupan prihod spaja preko crossJoin umesto posebnog collect()-a - sve se računa u jednom poslu, 1 akcija.

D. najprodavaniji proizvod i broj komada za svaki dan, svaki dan u svom redu ispod ovog:

2024-03-01 Maramice 100 kom 246
2024-03-02 Maramice 100 kom 305
2024-03-03 Pršuta 100g 281
2024-03-04 Paprika 1kg 208
2024-03-05 Četkica za zube 218
2024-03-06 Kroasan 199

D. broj akcija u sporom kodu: 13
D. broj akcija u vašem kodu: 1
D. šta je bilo sporo i šta ste promenili: Spori kod za svaki dan (6 dana) radi groupBy().orderBy().first() nad celom tabelom prodaje, pa za svaki dan još jedan filter().first() nad proizvodima - plus početni collect() za spisak dana: 1 + 6 + 6 = 13 akcija. 
Brzi kod radi jedno grupisanje po (datum, product_id), pa prozorsku funkciju row_number() da nađe najbolji proizvod po danu, i jedan broadcast join sa proizvodima da dobije naziv - sve u jednom poslu, 1 akcija.

E. prosečan račun sa karticom: 4526.82
E. prosečan račun bez kartice: 4560.3
E. prodavnica i tip kupca sa najvećim prosečnim računom, i iznos: Market Plus Medijana, bez kartice, 5413.9
E. broj akcija u sporom kodu: 6
E. broj akcija u vašem kodu: 2
E. šta je bilo sporo i šta ste promenili: Spori kod koristi Python UDF (sporiji od ugrađenih funkcija jer serijalizuje svaki red u Python i nazad) i ima 6 akcija (count() + po count()/agg().first() za oba tipa + finalni first()).
Brzi kod zamenjuje UDF sa F.when (nativna Spark funkcija, bez prebacivanja u Python), izbacuje nepotrebni count(), i broj/prosek po tipu računa u jednoj akciji - ukupno 2 akcije.