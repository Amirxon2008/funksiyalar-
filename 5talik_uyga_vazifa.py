#1
def kopaytma(a,b,c):
    return a * b * c
a = 23
b = 15
c = 7

natija = kopaytma(a,b,c)
print(natija)

#2
def musbat_manfiy_tekshir():
    son = int(input("Raqam kiriting: "))
    
    if son > 0:
        print(f"Bu son {son} musbat")
    elif son < 0:
        print(f"Bu son {son} manfiy")
    else:
        print("Bu son 0 ga teng")
    
#3
def ismlar_yozish():
    ismlar = []
    while True:
        ism = input("amirxon (to‘xtatish uchun 'stop' deb yozing): ")
        if ism.lower() == 'stop':
            break
        ismlar.append(ism)  
    print(ismlar)