# Plan Medallion arhitekture - BrzaKorpa dostave

## Bronze sloj

Izvor: dnevni CSV fajlovi iz `/Volumes/workspace/source/sirovi_fajlovi/dnevno/`
(jedan fajl = jedan dan). Ucitavaju se u `workspace.bronze.dostave`.

Dodatne kolone pri ucitavanju:
- `izvorni_fajl` (`_metadata.file_name`) - ime fajla, da se greska kasnije
  moze pratiti do tacnog dana i ponovo ucitati samo taj fajl.
- `ucitano_u` (`current_timestamp()`) - kada je red ucitan, za dijagnostiku.

Bez ciscenja - bronze ostaje "sirov", original se cuva netaknut.

## Silver sloj

`workspace.silver.dostave` se pravi iz `workspace.bronze.dostave`:

1. bez duplikata (potpune kopije reda)
2. kastovanje kolona u ispravne tipove (cene i vrednosti u float, id-jevi u int)
3. bez negativne cene (`delivery_fee >= 0`)
4. predaja nije pre preuzimanja (`dropoff_datetime >= pickup_datetime`)
5. nova kolona `trajanje_min` (razlika `dropoff_datetime` - `pickup_datetime`, u minutima)

Kolone `izvorni_fajl` i `ucitano_u` ostaju i u silver.

## Gold sloj

### 1. workspace.gold.dostave_po_danu

- Sadrzaj: broj dostava i ukupna vrednost porudzbina po danu.
- Poslovno pitanje: koji dani su najprometniji, postoji li obrazac po danu u nedelji.
- Jedan red = jedan dan.
- Zasto: dovoljno grubo za lak agregat na mesec/nedelju, dovoljno fino da se
  vidi dnevni obrazac. Po pojedinacnoj dostavi bi bilo previse redova za ovo
  pitanje.

### 2. workspace.gold.dostave_po_regionu

- Sadrzaj: broj dostava, prosecno trajanje (min) i procenat kasnih dostava,
  po regionu i kurirskoj sluzbi. Region dolazi iz `pickup_location_id` preko
  `workspace.source.zone_dostave`, obecano vreme iz `workspace.source.kurirske_sluzbe`.
- Poslovno pitanje: koja sluzba najcesce kasni i da li je to isto u svakom regionu.
- Jedan red = jedan region i jedna kurirska sluzba.
- Zasto: samo region bi pomesao sluzbe u jedan prosek, samo sluzba bi
  sakrio razlike po regionu. Kombinacija obe kolone omogucava i poredjenje
  sluzbi i JOIN sa drugim tabelama preko istog kljuca (region ili sluzba).
