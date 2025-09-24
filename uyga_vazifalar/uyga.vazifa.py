# 1
def hello_world():
    return "Hello world"
print(hello_world())

# 2
def add_numbers(m, n):
    return m + n
print(add_numbers(25, 15))

#3
def salom():
    ism = input("Ismingizni kiriting: ")
    print("Salom, " + ism)

#4
def faqat_toq_sonlar(lst):
    toq_sonlar = []
    for son in lst:
        if son % 2 != 0:
            toq_sonlar.append(son)
    return toq_sonlar

raqamlar = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
natija = faqat_toq_sonlar(raqamlar)
print("Toq sonlar:", natija)

#5
def meva(lst):
    max_soni = 0
    for meva in lst:
        miqdor = lst.count(meva)
        if miqdor > max_soni:
            max_soni = miqdor
    return max_soni

mevalar = ["nok", "olma", "gilos", "nok", "bexi"]
print(meva(mevalar))