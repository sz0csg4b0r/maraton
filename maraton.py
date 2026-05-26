# 01. olvasd be a fájl tartalmát, tárold el egy listába
eredmenyek = []

with open('eredmenyek.txt', 'r', encoding='utf-8') as beolvasas:
    for sor in beolvasas:
        sor = sor.strip().split(';')
        sor[0] = int(sor[0])  # SORSZAM
        sor[1] = sor[1]  # nev
        sor[2] = sor[2]  # orszag
        sor[3] = sor[3]  # nem
        sor[4] = int(sor[4])  # masodperc
        sor[5] = sor[5]  # datum
        eredmenyek.append(sor)

# print(eredmenyek)
print('2. feladat:')
# 02. hány eredmény található a listában?
print(f'A listában {len(eredmenyek)} eredmény található.')
print()
# 03. Hány kenyai és hány etióp versenyző adata van a listában (a fájlban ellenőrizd az országok írásmódját a feltételhez)
kenya = 0
etiop = 0
for futo in eredmenyek:
    if futo[2] == 'Etiópia':
        etiop += 1
    elif futo[2] == 'Kenya':
        kenya += 1
print('3. feladat:')
print(
    f'A listában {kenya} kenyai és {etiop} etióp versenyző eredménye szerepel. ')
print()
# 04. állapítsd meg hogy az eredmények közül hány % női eredmény és hány százalék férfi eredmény
noi = 0
for futo in eredmenyek:
    if futo[3] == 'nő':
        noi += 1


print('4. feladat:')
print(f'A listában az eredmények {noi/len(eredmenyek):.1%}-a női eredmény {1-(noi/len(eredmenyek)):.1%}-a férfi eredmény.')
print()

# 05. melyik futó tartja a világrekordot
minMP = eredmenyek[0][4]
nev = ''
for futo in eredmenyek:
    if futo[4]<minMP:
        minMP=futo[4]
        nev=futo[1]

print('5. feladat:')
print(f'A leggyorsabb futó a maratoni távon: {nev}')
print()


# 06. Írd ki a legjobb női időt óra perc másodperc formátumban és hogy ki érte el.
minMP = 9999
noinev = ''
for futo in eredmenyek:
    if futo[3]=='nő':
        if futo[4] < minMP:
            minMP = futo[4]
            noinev = futo[1]

ora = minMP // 3600
perc = (minMP % 3600) // 60
masodperc = (minMP % 3600) % 60

print('6. feladat:')
print(f'A leggyorsabb női futó a maratoni távon: {noinev}, ideje {ora} óra {perc} perc és {masodperc} másodperc')
print()
