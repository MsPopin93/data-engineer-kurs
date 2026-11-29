import pandas as pd

R = '/Volumes/bootcamp/northern_star/raw_2025_26/' 

m = pd.read_parquet(R + 'matches_2025_26.parquet')

print(m)

m.dtypes

#1. Analiza rezultata utakmica:

#1.1.Pronaći sve utakmice u kojima su oba tima postigla bar po jedan gol.
m.loc[(m['home_goals'] >= 1) & (m['away_goals'] >= 1)]


#1.2.Pronaći sve utakmice u kojima je domaćin pobedio sa tačno jednim golom razlike.
m.loc[(m['home_goals'] - m['away_goals'] == 1)]

#1.3. Koliko utakmica je završeno rezultatom 0:0? #26
len(m.loc[(m['home_goals'] == 0) & (m['away_goals'] == 0)])

#26 utakmica je završeno sa rezultatom nerešeno

#4.Prikazati 10 utakmica sa najviše ukupno postignutih golova.
m['total_goals'] = m['home_goals'] + m['away_goals']
m.nlargest(10, 'total_goals')

#2. Analiza jednog tima. Za tim po izboru:
#IVU

#2.1.Prikazati sve utakmice u kojima je učestvovao.
m.loc[(m['home_team'] == 'IVU') | (m['away_team'] == 'IVU')]

#2.2. Koliko je puta pobedio, izgubio i odigrao nerešeno?
#pobedio - 19 utakmica
len(m.loc[((m['home_team'] == 'IVU') & (m['home_goals'] > m['away_goals'])) |
      ((m['away_team'] == 'IVU') & (m['home_goals'] < m['away_goals']))
      ]
)

#nereseno - 6 utakmica
len(m.loc[((m['home_team'] == 'IVU') & (m['home_goals'] == m['away_goals'])) |
      ((m['away_team'] == 'IVU') & (m['home_goals'] == m['away_goals']))
      ]
)

#izgubio - 13 utakmica
len(m.loc[((m['home_team'] == 'IVU') & (m['home_goals'] < m['away_goals'])) |
      ((m['away_team'] == 'IVU') & (m['home_goals'] > m['away_goals']))
      ]
)

#2.3.Koliko je golova postigao kao domaćin, a koliko kao gost?

#domacin: 44
m.groupby('home_team')['home_goals'].sum().loc['IVU']


#gost: 21
m.groupby('away_team')['away_goals'].sum().loc['IVU']

#2.4.Pronaći utakmicu u kojoj je postigao najviše golova.

#MEČ SA NAJVIŠE GOLOVA

m['goals_IVU'] = 0 # stavljam 0 kao defaultnu vrednost za sve golove

m.loc[m['home_team'] == 'IVU', 'goals_IVU'] = m['home_goals']
m.loc[m['away_team'] == 'IVU', 'goals_IVU'] = m['away_goals']

m.nlargest(1, 'goals_IVU')


#3. Analiza stadiona:

#3.1. Prikazati sve različite stadione na kojima su odigrane utakmice.
# za listu jedinstvenih
m['stadium'].unique()


#3.2. Pronaći stadion na kojem je odigrano najviše utakmica.
m['stadium'].value_counts().head(1)
#prebrojavanje pojavljivanja
#svi stadioni su izjednačeni sa po 19 utakmica

#3.3. Za svaki stadion izračunati prosečnu posećenost.

m.groupby('stadium')['attendance'].mean()

#3.4. Prikazati pet stadiona sa najvećom prosečnom posećenošću.

m.groupby('stadium')['attendance'].mean().sort_values(ascending = False).head(5)
