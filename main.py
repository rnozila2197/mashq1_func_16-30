# 16
def tekshirish(son):
    if son % 2 == 0 and son % 3 == 0:
        return "Mos keladi"
    else:
        return "Mos emas"

res = tekshirish(6)
print(res)

# 17
def email_tekshir(email):
    if "@" not in email:
        return "Noto‘g‘ri email"
    else:
        return "To‘g‘ri email"

res = email_tekshir("jemfur696@gmail.com")
print(res)

# 19
def tekshirish(matn):
    if matn.isalpha():
        return "Faqat harf"
    else:
        return "Boshqa belgilar bor!"

res = tekshirish("djip32h")
print(res)

# 20
def ism(a):
    if not a[0].isupper():
        return "Ism notogri"
    else:
        return "Togri yozilgan"

res = ism("jamshid")
print(res)

# 21
baho = int(input("Bahoni kiriting: "))

if 90 <= baho <= 100:
    print("A")
elif 70 <= baho <= 89:
    print("B")
elif 50 <= baho <= 69:
    print("C")
else:
    print("Yiqildi")

# 22
def fasl_tekshir(oy):
    if oy in (12, 1, 2):
        return "Qish"
    else:
        return "Qish emas"

print(fasl_tekshir(5))

# 23
def sonlarni_tekshir(a, b):
    if a > b:
        return "1-son katta"
    else:
        return "2-son katta yoki teng"

print(sonlarni_tekshir(10, 5))

# 24
def tekshir_palindrom(matn):
    matn_tozalangan = matn.replace(" ", "").lower()

    if matn_tozalangan == matn_tozalangan[::-1]:
        return "Palindrom"
    else:
        return "Palindrom emas"


print(tekshir_palindrom("arra"))

# 25
def tekshir_login(login, parol):
    if login == "user" and parol == "1234":
        return "Tizimga kirdi"
    else:
        return "Xato ma'lumot"

print(tekshir_login("user", "1234"))

# 26
def musbat_tek(son):
    if son > 0 and son %  2 == 0:
        return "Musbat, juft"
    else:
        return "Boshqa son"

res = musbat_tek(4)
print(res)

# 27
def unli_undosh(harf):
    unli = "aeiouAEIOU"
    if harf in unli:
        return "Unli"
    else:
        return "Undosh"

print(unli_undosh("a"))

# 28
def kichik_harf(matn):
    if matn.islower() and matn.isalpha():
        return "Faqat kichik harf"
    else:
        return "Boshqa belgilar bor"

print(kichik_harf("salom"))

# 29
def ikki_son_musbat(a, b):
    if a > 0 and b > 0:
        return "Ikkalasi ham musbat"
    else:
        return "Kamida bittasi manfiy yoki nol"

print(ikki_son_musbat(5, 3))

# 30
def son_turi(son):
    if son < 0:
        return "Manfiy"
    elif son == 0:
        return "Nol"
    else:
        return "Musbat"

res = son_turi(-1)
print(res)
