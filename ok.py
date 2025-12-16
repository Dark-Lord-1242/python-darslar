# bozorlik=['Anor','Olma',"Mol go'shti",'Non']
# narx=[35000,15000,150000,5000]
# print("Narxlar (kg): Anor-35.000 so'm" \
# "               Olma-15.000 so'm" \
# "               Mol go'shti-150.000 so'm" \
# "               Non (donasi)-5000 so'm")
# anor=float(input("Anordan necha kilo? >>>"))
# olma=float(input("Olmadan necha kilo? >>>"))
# mg=float(input("Mol go'shtidan necha kilo? >>>"))
# non=float(input("Nondan nechta? >>>"))
# a=narx[0]*anor
# b=narx[1]*olma
# c=narx[2]*mg
# d=narx[3]*non
# print(bozorlik[0],a,"so'm")
# print(bozorlik[1],b,"so'm")
# print(bozorlik[2],c,"so'm")
# print(bozorlik[3],d,"so'm")
# print("Jami >>>",a+b+c+d,"so'm")



#                          #yangilangan versiyasi
# max1=str(input("1-mahsulotni kiriting >>>"))
# max2=str(input("2-mahsulotni kiriting >>>"))
# max3=str(input("3-mahsulotni kiriting >>>"))
# mahsulot=[max1,max2,max3]
# narx1=float(input(f"{max1} narxini kiriting >>>" ))
# narx2=float(input(f"{max2} narxini kiriting >>>" ))
# narx3=float(input(f"{max3} narxini kiriting >>>" ))
# narxlar=[narx1,narx2,narx3]
# birlik1=float(input(f"{max1}dan necha kilo? >>>"))
# birlik2=float(input(f"{max2}dan necha kilo? >>>"))
# birlik3=float(input(f"{max3}dan necha kilo? >>>"))
# birliklar=[birlik1,birlik2,birlik3]
# a=f"Siz {max1}dan {birlik1} kilo oldingiz, sizdan {narx1*birlik1} so'm"
# b=f"Siz {max2}dan {birlik2} kilo oldingiz, sizdan {narx2*birlik2} so'm"
# c=f"Siz {max3}dan {birlik3} kilo oldingiz, sizdan {narx3*birlik3} so'm"
# print(f"{a}\n{b}\n{c}")
# print("Jami:",birlik1*narx1+birlik2*narx2+birlik3*narx3,"so'm")




# hisobot
# 1-laborotoriya
# Dasturlash
# Yo'ldoshev Axmadullo 88-25 guruh
# Mavzu: O'ZGARUVCHILAR BILAN ISHLASH

# ism=str(input("Ismingizni kiriting:\n>>>"))
# fam=str(input("Familliyangizni kiriting:\n>>>"))
# gr=int(input("Guruhingizni kiriting:\n>>>"))
# yosh=int(input("Yoshingizni kiriting:\n>>>"))
# yil=int(input("Tug'ilgan yilingizni kiriting:\n>>>"))
# jins=int(input("Qiz bolamisiz? ha=1, yo'q=0:\n>>>"))
# baho=int(input("A'lochimisiz? ha=1, yo'q=0:\n>>>"))
# vazn=float(input("Vazningizni kiriting:\n>>>"))
# ok=jins==1
# ok2=baho==1
# print(f"{ism} {fam} {gr}-25 guruh talabasi\nYoshi: {yosh} da\n{yil} da tug'ilgan\nQiz bolami?: {ok}\nA'lochimi?: {ok2}\nVazni {vazn} kg")


# 2-laborotoriya
# Dasturlash
# Yo'ldoshev Axmadullo 88-25 guruh
# Mavzu: Matematik funksiyalar bilan ishlash

# import math
# a=float(input("a ni kiriting: a="))
# x=float(input("x ni kiriting: x="))
# k=float(input("k ni kiriting: k="))
# m=float(input("m ni kiriting: m="))
# y=((pow((a-math.sin(x)**2),0.5)+math.log(math.pi*x))/(math.cos(x)-math.sin(k)))+(pow((math.cos(m)-math.sin(x)),0.5)/(math.sin(k)))
# print(f"Misol javobi: {y}")


# 3-laborotoriya 
# Dasturlash
# Yo'ldoshev Axmadullo 88-25 guruh
# Mavzu: Shart operatorlari bilan ishlash

# import math
# x=float(input("x ni kiriting: x="))
# t=float(input("t ni kiriting: t="))
# a=float(input("a ni kiriting: a="))
# y1=(2*pow(x,2)-math.sin(x))/(a+t)-3*x
# y2=(a*pow(t,2)-math.sin(x)-2*x)/(pow(t,2)-math.sin(x)-3)
# y3=(2*a*math.sin(t)-2*x*math.sin(t)-23*t-pow(t,2))/(a-x-1)
# if x<0 and t>0:
#     print(f"1-misol javobi:{y1}")
# else:
#     print("1-misol uchun xato qiymatlar kiritildi")
# if t<0 and x>0:
#     print(f"2-misol javobi:{y2}")
# else:
#     print("2-misol uchun xato qiymatlar kiritildi ")
# if t>0 and x>0:
#     print(f"3-misol javobi:{y3}")
# else:
#     print("3-misol uchun xato qiymatlar kiritildi")


# 4-laborotoriya 
# Dasturlash
# Yo'ldoshev Axmadullo 88-25 guruh
# Mavzu: To'liq shart operatorlari
# Masala: -999 dan 999 oralig'ida sonlar berilgan berilgan sonni 2 xonali musbat juft son 3 xonali musbat toq son va h.k ekanligi aniqlovchi dastur tuzing

# a=int(input("-999 dan 999 gacha son kiriting: a="))
# if a in range(-999,1000):
#     if a in range(10,100,2):
#         print("2 xonali juft son")
#     elif a in range(11,100,2):
#         print("2 xonali toq son")
#     elif a in range(100,1000,2):
#         print("3 xonali juft son")
#     elif a in range(101,1000,2):
#         print("3 xonali toq son")
#     elif a in range(-98,-9,2):
#         print("manfiy 2 xonali juft son")
#     elif a in range(-99,-11,2):
#         print("mnfiy 2 xonali toq son")
#     elif a in range(-998,-99,2):
#         print("manfiy 3 xonali juft son")
#     elif a in range(-999,-100,2):
#         print("manfiy 3 xonali toq son")
#     elif a==0:
#         print("son 0 ga teng")
# else:
#     print("Xato son")


# 5-laborotoriya 
# Dasturlash
# Yo'ldoshev Axmadullo 88-25 guruh
# Mavzu: Takrorlnuvchi jarayonlarni dasturlash
# 20 ta meva nomidan tashkil topgan massiv tuzing va massiv elementlarini sikl yordamida ketma-ket va tagma-tag ekranga chiqaruvchi dastur tuzing.

# mevalar=["olma",'anor','behi','shaftoli','ananas','kivi','xurmo','banan','mandarin','apelsin','kokos','nok','uzum','qulupnay','mango','papaya','maymunjon','gilos','olcha',"do'lana"]
# for meva in mevalar:
#     print(meva, end=" ")
# for meva in mevalar:
#     print(meva)


# 6-laborotoriya 
# Dasturlash
# Yo'ldoshev Axmadullo 88-25 guruh
# Mavzu: Takrorlanuvchi jarayonlarni dasturlash
# Foydalanuvchi A va B butun sonlarni kiritadi(A<B). A dan B gacha bo'lgan barcha butun sonlar(A va B ham) kublari yig'indisini chiqaruvchi dastur tuzing

# A=int(input("A sonni kiriting, A="))
# B=int(input("B sonni kiriting, B="))
# S=0
# for i in range(A,B+1):
#     S+=i*i*i
# print(f"Javob: {S}")    


# 7-laborotoriya 
# Dasturlash
# Yo'ldoshev Axmadullo 88-25 guruh
# Mavzu: Takrorlanuvchi jarayonlarni dasturlash
# N butun soni va sonlr o'qida 2 ta A va B nuqta berilgan A va B haqiqiy son, AB kesmani teng N ta kesmaga bo'ling,-->
# --> AB kesmada ajratilgan barcha nuqtalar uchun f(x)=x^2-3*x funksiya qiymatini ekranga chiqaruvchi dastur tuzing

# A=int(input("A sonni kiriting, A="))
# B=int(input("B sonni kiriting, B="))
# N=int(input("N sonni kiriting, N="))
# nuqtalar=[]
# s=0
# for x in range(A,B+1):
#     if ((x+1)-A)%N==0:
#         nuqtalar.append(x)
# print(f"Barcha mavjud nuqtalar:{nuqtalar}")
# for nuqta in nuqtalar:
#     y=pow(nuqta,2)-3*nuqta
#     print(f"Javobi: {y}")

