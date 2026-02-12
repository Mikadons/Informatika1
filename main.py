odgovori=0
p1=""
p2=""
p3=""
p4=""
p1=input('''
Koja je najveca nizija u Aziji?
a) Zapadno-sibirska
b) Mesopotamija
''').lower()
if p1=="a" or p1=="1" or p1=="Zapadno-sibirska":
    print("Taćno")
    odgovori+=1
else:
    print("Netaćno")

p2=input('''
Ko je Tomas Džeferson?
a) Autor Deklaraciji o nezavisnosti
b) Predvoditelj Americke revolucije
v) Predvoditelj Francuske revolucije
''').lower()
if p2=="a" or p2=="1" or p2=="Autor deklaraciji o nezavisnosti":
    print("Taćno")
    odgovori+=1
else:
    print("Netaćno")

p3=input('''
Sta je pocelo 1804?
a) 2 Srpski ustanak 
b) 1 Srpski ustanak
c) 1 Svetski Rat
''').lower()

if p3=="b" or p3=="2" or p3=="1 Srpski ustanak":
    print("Taćno")
    odgovori+=1
else:
    print("Netaćno")


p4=input('''
Kada je poceo 1 Svetski rat?
a) 1714
b) 1814
c) 1914
''').lower()
if p4=="c" or p4=="3" or p4=="1914":
    print("Taćno")
    odgovori+=1
else:
    print("Netaćno")

print('''🎉🎉🎉Cesitamo! Odgovorili ste tacno 
na''',odgovori, '''od 4 pitanja🎉🎉🎉''')