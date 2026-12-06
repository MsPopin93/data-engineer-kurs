# Namena sema: raw, refined, modeled - BrzaKorpa dostave februar 2024

## workspace.raw

Izvor: fajlovi iz `/Volumes/workspace/raw/fajlovi/` (dnevni CSV fajlovi za dostave, 
JSON fajlovi za kurirske_sluzbe i zone_dostave).

Ucitano bez ikakvih izmena - sirovi podaci, onakvi kakvi
su stigli iz izvora, ukljucujuci greske u formatu (npr. `delivery_fee` kao
tekst sa decimalnim zarezom umesto tacke) i eventualne NULL vrednosti.

Dodatne kolone pri ucitavanju:
- `izvorni_fajl` (`_metadata.file_name`) - ime fajla, da se greska kasnije
  moze pratiti do tacnog dana i ponovo ucitati samo taj fajl.
- `ucitano_u` (`current_timestamp()`) - kada je red ucitan, za dijagnostiku.

Tabele: `raw.dostave`, `raw.kurirske_sluzbe`, `raw.zone_dostave`.

## workspace.refined

`refined.dostave` se pravi iz `raw.dostave`, bez kolone `izvorni_fajl`:

1. bez duplikata
2. bez redova gde je `package_count` 0 (prazno ostaje)
3. bez redova sa negativnom cenom (`delivery_fee >= 0`)
4. bez redova gde je `delivery_distance` 0 ili manje, ili vece od 100
   (prazno ostaje)
5. bez redova gde je predaja pre preuzimanja
   (`dropoff_datetime >= pickup_datetime`)
6. kastovanje kolona u ispravne tipove (cene i vrednosti u float, id-jevi
   u int, `delivery_fee` prvo ocisceno od decimalnog zareza)
7. nova kolona `trajanje_min` (razlika `dropoff_datetime` - `pickup_datetime`,
   u minutima)

Ovde ocekujemo podatke spremne za dalju obradu, ali jos uvek na nivou
pojedinacne dostave (ne agregirano).

## workspace.modeled

Podaci pripremljeni za analizu - agregacije i izvestaji (dostave_po_danu - dan, broj_dostava, uk_vrednost_porudzbina,
kasnjenja - po regionu preuzimanja i kurirskoj sluzbi).

Ovde ocekujemo manji broj redova, grupisanih po dimenzijama koje su bitne
za poslovna pitanja (npr. jedan red po danu, ili po regionu i kurirskoj
sluzbi)
