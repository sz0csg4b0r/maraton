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

kenyaDb = 0
etiopDb = 0

for futo in maraton:
    if futo[2]=="Kenya":
        kenyaDb += 1
    elif futo[2]=="Etiópia":
        etiopDb +=1 

print(f'A listában {etiopDb} fő etióp {kenyaDb} fő kenyai futó található.')



nokDb = 0
for futo in maraton:
    if futo[3]=='nő':
        nokDb +=1

ferfiDb = len(maraton) - nokDb
#print(ferfiDb)
print(f'A futók {nokDb/len(maraton)*100} nő és {ferfiDb/len(maraton)} % férfi')
