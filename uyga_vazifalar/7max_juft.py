numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]

juft_sonlar = [son for son in numbers if son % 2 == 0]

if juft_sonlar:
    eng_katta_juft = max(juft_sonlar)
    print(eng_katta_juft)
else:
    print("Juft sonlar mavjud emas.")