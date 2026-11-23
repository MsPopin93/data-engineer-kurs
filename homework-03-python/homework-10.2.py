import numpy as np

#1. Sistem beleži broj aktivnih korisnika tokom 12 uzastopnih sati.

#Potrebno je:
#1.1. Prikazati broj korisnika za peti sat.
#1.2. Prikazati broj korisnika za poslednja četiri sata.
#1.3. zračunati ukupan broj aktivnih korisnika kroz svih 12 sati.
#1.4. Izračunati prosečan broj korisnika po satu.
#1.5. Pronaći sat sa najvećim brojem korisnika.

korisnici = np.array([120, 135, 98, 150, 200, 180, 90, 60, 75, 110, 140, 160])
print(korisnici)

#1.1 
print(korisnici[5-1])

#1.2
print(korisnici[-4:])

#1.3
print(korisnici.sum())

#1.4
print(korisnici.mean())

#1.5
print(korisnici.argmax())

#2. Sistem beleži CPU, RAM i disk usage za pet različitih servera.
#Redovi predstavljaju servere, a kolone CPU, RAM i disk usage.

#Potrebno je:
#2.1 Prikazati dimenzije matrice.
#2.2 Prikazati broj servera i broj metrika.
#2.3 Izračunati prosečnu vrednost svake metrike.
#2.4 Izračunati prosečnu potrošnju resursa za svaki server.
#2.5 Pronaći server sa najvećom prosečnom potrošnjom resursa.

serveri = np.array([
    [45, 60, 70],   # server 1: CPU=45%, RAM=60%, disk=70%
    [80, 55, 40],   # server 2
    [30, 90, 85],   # server 3
    [65, 70, 50],   # server 4
    [55, 40, 95]    # server 5
])

#2.1
serveri.shape

#2.2
print(serveri.shape[0])  #broj servera
print(serveri.shape[1])  #broj metrika

#2.3
print(serveri.mean(axis=0))

#2.4
print(serveri.mean(axis=1))

#2.5
print(serveri.mean(axis=1).argmax())

#3. Sistem beleži vreme izvršavanja 15 različitih procesa u sekundama. Potrebno je:

#3.1 Pronaći sve procese koji su trajali duže od 100 sekundi.
#3.2 Pronaći procese koji su trajali između 40 i 100 sekundi.
#3.3 Izbrojati procese koji su trajali kraće od 50 sekundi.
#3.4 Pronaći indekse procesa koji su trajali duže od 100 sekundi.
#3.5 Izračunati prosečno vreme izvršavanja svih procesa.

procesi = np.array([45, 120, 30, 95, 150, 60, 20, 110, 75, 40, 130, 55, 90, 15, 105])

#3.1 
print(procesi[procesi > 100])

#3.2
print(procesi[(procesi > 40) & (procesi < 100)])

#3.3
kraci_procesi = procesi[procesi < 50]
print(len(kraci_procesi))

#3.4
np.where(procesi > 100)

#3.5
print(procesi.mean())

#4. Prodavnica beleži prihode od četiri različite kategorije proizvoda tokom šest meseci. Redovi predstavljaju kategorije proizvoda, a kolone mesece. 

# Potrebno je:
#4.1 Izračunati ukupan prihod svake kategorije proizvoda.
#4.2 Izračunati ukupan prihod za svaki mesec.
#4.3 Pronaći kategoriju proizvoda sa najvećim ukupnim prihodom.
#4.4 Pronaći mesec sa najvećim ukupnim prihodom.
#4.5 Izračunati prosečan prihod po kategoriji proizvoda.
#4.6 Izračunati prosečan mesečni prihod svih kategorija.

prihodi = np.array([
    [1200, 1500, 1100, 1800, 1600, 2000],  # kategorija 1
    [900,  950,  1000, 1100, 1050, 1200],  # kategorija 2
    [2000, 2200, 1900, 2500, 2300, 2600],  # kategorija 3
    [500,  600,  550,  700,  650,  800]    # kategorija 4
])

#4.1
print(prihodi.sum(axis=1))

#4.2
print(prihodi.sum(axis=0))

#4.3
print(prihodi.sum(axis=1).argmax())

#4.4
print(prihodi.sum(axis=0).argmax())

#4.5
print(prihodi.mean(axis=1))

#4.6
print(prihodi.mean(axis=0))

#5. Sistem beleži prosečne dnevne temperature tokom 15 dana. Neki podaci nedostaju ili nisu validni.
#Validna temperatura mora biti između -20 i 50 stepeni. Potrebno je:

#5.1 Identifikovati nedostajuće vrednosti.
#5.2 Identifikovati nevalidne temperature (vrednosti manje od -20 ili veće od 50).

#5.3 Pronaći indekse nevalidnih vrednosti.
#5.4 Izračunati broj nedostajućih i nevalidnih vrednosti.
#5.5 Izračunati procenat nevalidnih i nedostajućih zapisa zajedno.
#5.6 Kreirati novi niz koji sadrži samo validne temperature.
#5.7 Izračunati prosečnu temperaturu bez nedostajućih i nevalidnih vrednosti.

temperature = np.array([22.0, 18.5, np.nan, 25.0, -25.0, 15.0, np.nan, 60.0, 20.5, 19.0, 17.5, 21.0, -5.0, np.nan, 23.0])

#5.1
print(np.isnan(temperature))

#5.2
nevalidne =(temperature < -20) | (temperature > 50)
print(nevalidne)

#5.3
np.where(nevalidne)

#5.4
broj_nevalidnih = np.sum(nevalidne)  # broj nevalidnih vrednosti
broj_nedostajucih = np.sum(np.isnan(temperature))  # broj nedostajućih vrednosti
print(broj_nedostajucih, broj_nevalidnih)

#5.5
print((broj_nevalidnih + broj_nedostajucih) / len(temperature) *100)

#5.6
validne_maska = ~np.isnan(temperature) & ~nevalidne
validne_temperature = temperature[validne_maska]
print(validne_temperature)

#5.7
print(validne_temperature.mean())
