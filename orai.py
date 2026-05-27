maraton = []

beolvasas = open('eredmenyek.txt', 'r', encoding='utf-8')
for sor in beolvasas:
    sor = sor.strip().split(';')
    sor[0] = int(sor[0])   # sorszám
    sor[1] = sor[1]   # név
    sor[2] = sor[2]   # ország
    sor[3] = sor[3]   # nem
    sor[4] = int(sor[4])   # idő/ mp
    sor[5] = sor[5]   # dátum
    maraton.append(sor)

#print(maraton)

print('2. feladat')
print(f'A listában {len(maraton)} eredmény található')
print()
kenyaDb = 0
etiopDb = 0

for futo in maraton:
    if futo[2]=="Kenya":
        kenyaDb += 1
    elif futo[2]=="Etiópia":
        etiopDb +=1 
print('3. feladat:')
print(f'A listában {etiopDb} fő etióp {kenyaDb} fő kenyai futó található.')
print()

nokDb = 0
for futo in maraton:
    if futo[3]=='nő':
        nokDb +=1

ferfiDb = len(maraton) - nokDb
#print(ferfiDb)
print('4. feladat:')
#print(f'A futók {nokDb/len(maraton)*100} nő és {ferfiDb/len(maraton)*100} % férfi')
#print(f'A futók {nokDb/len(maraton)*100:.2f} nő és {ferfiDb/len(maraton)*100:.2f} % férfi')
print(f'A futók {nokDb/len(maraton):.1%} nő és {ferfiDb/len(maraton):.1%} férfi')
print()


#minIdo = maraton[0][4]
minIdo = 99999
minNev = ""

for futo in maraton:
    if futo[4]<minIdo:
        minIdo=futo[4]
        minNev=futo[1]

print('5. feladat:')
print(f'A leggyorsabb futó a maratoni távon {minNev}')

#minIdo = maraton[0][4]
minIdo = 99999
minNev = ""

for futo in maraton:
    if futo[3]=="nő":
        if futo[4]<minIdo:
            minIdo=futo[4]
            minNev=futo[1]

print('6. feladat:')

ora = minIdo // (60 * 60)
perc = (minIdo % 3600 ) // 60
mp = (minIdo % 3600 ) % 60

print(f'A leggyorsabb női futó a maratoni távon {minNev} ideje: {ora} óra {perc} perc {mp} másodperc')

#K betűvel kezdődik
for futo in maraton:
    if futo[1].startswith('K'):
        print(futo[1])

# 'to'
for futo in maraton:
    if futo[1].endswith('to'):
        print(futo[1])



maxeBetuDb = 0
maxeBetuNev = ''

for futo in maraton:
    eBetuDb = 0
    for betu in futo[1]:
        if betu == 'e' or betu == 'E':
            eBetuDb += 1
    if eBetuDb>maxeBetuDb:
        maxeBetuDb = eBetuDb
        maxeBetuNev = futo[1]

print(maxeBetuNev, maxeBetuDb)
