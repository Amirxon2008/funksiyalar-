numbers = [11, 25, 33, 42, 57, 68]

toq_sonlar = [son for son in numbers if son % 2 != 0]

if toq_sonlar:
    eng_kichik_toq = min(toq_sonlar)
    print(eng_kichik_toq)
else:
    print("Toq sonlar mavjud emas.")