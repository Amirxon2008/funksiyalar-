def faqat_toq_sonlar(lst):
    toq_sonlar = []
    for son in lst:
        if son % 2 != 0:
            toq_sonlar.append(son)
    return toq_sonlar

raqamlar =[25, 65, 34, 76, 250, 43, 55]
natija = faqat_toq_sonlar(raqamlar)
print("Toq sonlar:", natija)
