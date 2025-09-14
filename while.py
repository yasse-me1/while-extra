#1 1 dan 100 gacha bo‘lgan barcha toq sonlarning yig‘indisini hisoblang.
# sum1 = 0
for i in range(1,101,2):
    sum1+=i
print(sum1)
#2 1 dan 50 gacha bo‘lgan sonlardan 3 ga karralilarini chiqarib bering.
for i in range(1,51):
    if i%3==0:
        print(i)
#3 . Berilgan n sonining ko‘paytirish jadvalini (n x 1, n x 2, ...) chiqaruvchi dastur yozing.

#4 10 ta sondan iborat ro‘yxat berilgan. Musbat sonlarni alohida chiqarib bering.
list1 = [1,2,-8,5,6,-7,-5,-7,5,-1]
for num in list1:
    if num > 0:
        print(num)
# #5 1 dan 100 gacha bo‘lgan sonlar orasidan faqat kvadrat sonlarni chiqaring.

# #6 1 dan n gacha bo‘lgan barcha sonlarni chiqarib, ularning kvadratlarini yig‘indisini hisoblang.
sum1 = 0
n = int(input("n sonni kiriting: "))
for num in range(1,n+1,1):
    sum1+=i**2
# print(sum1)
# #7 Matn berilgan ('salom dunyo'). Undagi barcha unli harflarni sanab chiqaring.
text = "Salom dunyo"
vowels = "aoueio'"
num = 0
for letter in text:
    if letter in vowels:
        num+=1
print(num)
# #8 1 dan 50 gacha bo‘lgan barcha sonlardan faqat 7 ga bo‘linadiganlarni chiqarib bering.
for i in range(1,51,1):
    if i%7==0:
        print(i)
# #9  Ro‘yxatda berilgan sonlardan eng kattasini toping (for bilan).
list1 = [1,2,-8,5,6,-7,-5,-7,5,-1]
max1 = 0
for i in list1:
    if i > max1:
        max1=i
print(max1)
# #10  1 dan 20 gacha bo‘lgan sonlar orasidan juft sonlarni ko‘paytmasini toping.
for i in range(1,21,1):
    if i%2==0:
        print
# 11 1 dan 30 gacha bo‘lgan sonlardan faqat 5 ga bo‘linadiganlarini ekranga chiqaring.
for i in range(1,31,1):
    if i%5==0:
        print(i)
# 12 Berilgan ro‘yxatdan manfiy sonlarni alohida ro‘yxatga oling.
list1 = [1, 2, -8, 5, 6, -7, -5, -7, 5, -1]
negativenum = []
for num in list1:
    if num < 0:
        negativenum.append(num)
    print(negativenum)
# #13 Berilgan matndan faqat raqamlarni chiqarib bering.
# text = input("Matnni kiriting: ")
# #14  1 dan 50 gacha bo‘lgan sonlardan faqat 13 ga bo‘linadiganlarni chiqarib bering.
for i in range(1,51,1):
    if i%13==0:
        print(i)
# #15  Ro‘yxatda berilgan sonlardan eng kichik toq sonni toping.
# min1 = None   # start with nothing
# for i in list1:
#     if i % 2 != 0:   # odd number check
#         if min1 is None or i < min1:
#             min1 = i
list1 = [1,2,-8,5,6,-7,-5,-7,5,-1]
min1 = 0
for i in list1:
    if i%3==0:
        if i < min1:
            print(min1)
# #16 * yordamida 3x3 kvadrat chiqaring.
for i in range(3):
    print('*' * 3)
# #17 * yordamida pasayuvchi uchburchak shakl chiqaring.
n = 5
for i in range(n, 0, -1):
    print("* " * i)
# #18  Har xil 2 ta ro‘yxat berilgan. Ularning barcha kombinatsiyalarini chiqaring.
# #19 n soni berilgan. Ko‘paytirish jadvalini (1 dan n gacha) butun matritsa ko‘rinishida chiqaring.
# #20 1 dan 20 gacha sonlar uchun ularning kvadrat va kubini jadval ko‘rinishida chiqaring.
for i in range(1,21):
    print(i**2,i**3)
# #21  1 dan n gacha bo‘lgan sonlarni chiqarib bering.
n = int(input("n sonini kiriting: "))
for i in range(1,n+1,1):
    print(i)
# #22 Foydalanuvchi 0 kiritmaguncha sonlarni yig‘ish dasturini tuzing.
# #23 1 dan 100 gacha bo‘lgan barcha sonlarning yig‘indisini hisoblang (while bilan).
i = 1
sum1 = 0
while i <= 100:
    sum1 += i
    i += 1
print(sum1)
# #24 Foydalanuvchi kiritgan sonning raqamlar yig‘indisini hisoblang.
num = int(input("Sonni kiriting: "))
yuzlik = num//100
onlik = (num // 10) % 10
birlik = num%10
print(yuzlik+onlik+birlik)
# #25 2 ning darajalarini (2^1, 2^2, ...) chiqarib boring, 1000 dan oshguncha.
n = 0
while 2**n <= 1000:
    print(f"2^{n} = {2**n}")
    n += 1
# #26 * yordamida 5x5 kvadrat yasang.
for i in range(5):
    print("*"*5)
# #27 Foydalanuvchi kiritgan son bo‘yicha uchburchak shakl chizing.
num = int(input("Enter the row number of triangle: "))
for i in range(1,num+1):
    print("*"*i)
# 28 1 dan 10 gacha bo‘lgan sonlarning ko‘paytirish jadvalini (i x j) chiqarib bering.
# for i in range(1,10):
# 29 Har bir qatorida raqamlar ketma-ketligi (masalan, 1, 12, 123) bo‘lgan uchburchak yasang.
num = int(input("Enter the row of numbers: "))
for i in range(1,num+1):
    for j in range(1, i+1):
        print(j)

# num = int(input("Enter the row of numbers: "))
# for i in range(1, num+1):
#     for j in range(1, i+1):
#         print(j, end="")
#     print()
# 30  while ichida while yordamida 2 ta ro‘yxat elementlarini juftlab chiqarib bering.
# 31  1 dan 100 gacha bo‘lgan sonlardan faqat 7 ga bo‘linadiganlarini chiqarib bering.
for i in range(1, 101):
    if i % 7 == 0:
        print(i)
# #32  Foydalanuvchi kiritgan son musbat bo‘lsa davom etsin, manfiy bo‘lsa to‘xtasin.
while True:
    num = int(input("Enter a number: "))
    if num > 0:
        print("Musbat son kiritdingiz davom eting")
        continue
    else:
        num < 0
    print("Manfiy son kiritdingiz")
    break
# #33  1 dan n gacha bo‘lgan sonlardan faqat toq sonlarni chiqaring.
n = int(input("Sonni kiriting: "))
for num in range(1,n+1):
    if num%2!=0:
        print(num)
# #34 Raqam kiritiladi. Agar raqam juft bo‘lsa, uni yig‘indiga qo‘shing. Juft bo‘lmasa tashlab ketilsin.
# #35  1 dan n gacha sonlar orasidan 3 va 5 ga bo‘linadiganlarini chiqarib bering.
n = int(input("Enter a number n: "))
for i in range(1,n+1):
    if i%3==0 and i%5==0:
        print(i)
# 36  Foydalanuvchi son kiritadi. 0 kiritilganda sikl to‘xtasin.
while True:
    num = int(input("Enter a number (if you enter 0 the cycle stops): "))
    if num == 0:
        print("You entered 0")
        break
# 37 1 dan 100 gacha sonlarni chiqaring, lekin son 50 ga yetganda siklni to‘xtating.
for i in range(1, 101, 1):
    if i == 50:
        break
    print(i)
#38  Ro‘yxatdagi elementlarni chiqarib boring, manfiy son uchrasa sikl to‘xtasin.
list1 = [1,2,-8,5,6,-7,-5,-7,5,-1]
for i in list1:
    if i < 0:
        continue
    print(i)
#39 Matn berilgan. Harflarni chiqarib boring, bo‘sh joyga yetganda to‘xtasin. (xato)
text = input("Matnni kiriting: ")
for letter in text:
    if letter in text==" ":
        print("Empty space")
#40 Foydalanuvchi parol kiritadi. Agar to‘g‘ri bo‘lsa Welcome, aks holda 3 urinishdan keyin sikl to‘xtasin.
while True:
    password1 = "1234"
    password = (input("Please enter your password: "))
    if password1 == password:
        print("Right password: ")
        break
    else: 
        print("Password is wrong")
#41 1 dan 30 gacha bo‘lgan sonlarni chiqaring, lekin 3 ga bo‘linadiganlarini tashlab ketilsin.
for i in range(1,31):
    if i%3==0:
        continue
    print(i)
#42 Ro‘yxatdagi elementlarni chiqarib boring, lekin matn bo‘lmagan elementlar tashlab ketilsin. (xato)
list1 = [1,2,"salom",5,"dunyo",-1]
for element in list1:
    if element is not str:
        print(element)
        continue
#43 1 dan 50 gacha bo‘lgan sonlarni chiqaring, faqat toqlari chiqsin, juftlari o‘tkazib yuborilsin.
for i in range(1,50):
    if i%2==0:
        continue
    print(i)
#44 Matn berilgan. Undan faqat unli harflar chiqarilsin, qolganlari o‘tkazib yuborilsin.
text = input("Enter the text: ")
vowels = "aouieo'"
for letters in text:
    if letters in vowels:
        print(letters)
#45 Foydalanuvchi kiritgan sonlardan manfiylari tashlab ketilsin, faqat musbatlari yig‘ilsin. (xato)
musbatlar = []
while True:
    number = int(input("Enter the number: "))
    if number > 0:
        print(musbatlar.append(number))
#46 . Foydalanuvchi son kiritadi. U tub bo‘lguncha davom etadi, tub bo‘lsa to‘xtaydi.
#47 1 dan 100 gacha bo‘lgan sonlarni chiqarib boring, faqat palindrom sonlar chiqsin.
#48 Matn kiritiladi. Faqat kichik harflar chiqarilsin, katta harflar tashlab ketilsin.
text = input("Enter the text: ")
for letter in text:
    if letter.islower():
        print(letter)
#49 1 dan 50 gacha bo‘lgan sonlarni chiqarib boring, faqat kvadrat sonlar chiqsin (1, 4, 9, 16, ...).
#50 Ro‘yxatdagi elementlardan faqat takrorlanmaganlarini chiqarib bering (set ishlatmasdan).





