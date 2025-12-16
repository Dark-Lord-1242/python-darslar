# import math
# a=float(input("a ni kiriting: a="))
# x=float(input("x ni kiriting: x="))
# b=float(input("b ni kiriting: b="))
# c=float(input("c ni kiriting: c="))
# degree=180/math.pi
# y=(pow((x+a),(1/2)))/(math.sin(x*degree)+(abs(x)))-1+pow(x,4)
# y1=(pow((x+a),(1/2)))/(math.sin(x*degree)+(abs(x)))-a*pow(x,2)-b*x+c
# y2=a*pow(x,2)-b*x+c-abs((math.log(a,x))/(pow((x+a),(1/2))))
# y3=(pow((x+a),(1/2)))/(math.sin(x*degree)+(abs(x)))-abs((math.log(a,x))/(pow((x+a),(1/2))))
# y4=math.pi-3*x-(pow((x+a),(1/2)))/(math.sin(x*degree)+(abs(x)))
# y5=math.pi-3*x-abs((math.log(a,x))/(pow((x+a),(1/2))))
# y6=math.pi-a*pow(x,2)-b*x+c-(pow((x+a),(1/2)))/(math.sin(x*degree)+(abs(x)))
# print(f"1-misol javobi: {y}\n2-misol javobi: {y1}\n3-misol javobi: {y2}\n4-misol javobi: {y3}\n5-misol javobi: {y4}\n6-misol javobi: {y5}\n7-misol javobi: {y6}")


#                                        #yozma masalalar
# a=float(input("a="))
# b=float(input("b="))
# y1=a+b
# y2=a*b
# y3=a**2
# y4=b**2
# y5=abs(a)
# y6=abs(b)
# print(f"a va b yig'indisi: {y1}\na va b sonlar ko'paytmasi: {y2}\na soninig kvadrati: {y3}\nb soninig kvadrati: {y4}\na va b sonlari moduli: {y5}, {y6}")

# R1=float(input("1-aylana radiusini kiriting: R1="))
# R2=float(input("2-aylana radiusini kiriting: R2="))
# S1=math.pi*pow(R1,2)
# S2=math.pi*pow(R2,2)
# S3=abs(S1-S2)
# print(f"1-aylana yuzi: {S1}\n2-aylana yuzi: {S2}\nYuzlar ayirmasi: {S3}")

# L=float(input("Aylana uzunligi: L="))
# R=L/(2*math.pi)
# S=math.pi*pow(R,2)
# print(f"Aylana radiusi: {R}\nAylana yuzi: {S}")

# S=float(input("Aylana yuzi: S="))
# D=2*pow((S/math.pi),(1/2))
# L=2*math.pi*(D/2)
# print(f"Aylana diametri: {D}\nAylana uzunligi: {L}")

# A=float(input("A nuqtani kiriting: A="))
# B=float(input("B nuqtani kiriting: B="))
# C=float(input("C nuqtani kiriting: C="))
# AB=abs(A)+abs(B)
# BC=abs(B)+abs(C)
# y=AB+BC
# print(f"AB kesma uzunligi: {AB}\nBC kesma uzunligi: {BC}\nKesmalar yig'indisi:{y}")

# x=float(input("x ni kiriting: x="))
# y=float(input("y ni kiriting: y="))
# P=2*(x+y)
# S=x*y
# print(f"To'rtburchak perimetri: {P}\nTo'rtburchak yuzi: {S}")

# x1=float(input("x1 nuqtani kiriting: x1="))
# x2=float(input("x2 nuqtani kiriting: x2="))
# x3=float(input("x3 nuqtani kiriting: x3="))
# y1=float(input("y1 nuqtani kiriting: y1="))
# y2=float(input("y2 nuqtani kiriting: y2="))
# y3=float(input("y3 nuqtani kiriting: y3="))
# n1=pow((((x2-x1)**2)+((y2-y1)**2)),(1/2))
# n2=pow((((x3-x2)**2)+((y3-y2)**2)),(1/2))
# n3=pow((((x3-x1)**2)+((y3-y1)**2)),(1/2))
# print(f"Nuqtalar orasidagi masofa:\n1) {n1}\n2) {n2}\n3) {n3}")

# A=float(input("A ni kiriting: A="))
# B=float(input("B ni kiriting: B="))
# C=float(input("C ni kiriting: C="))
# s1=B
# s2=C
# s3=A
# print(f"Aralash sonlar: {s1},{s2},{s3}")


# a=float(input("a sonini kiriting: a="))
# b=float(input("a sonini kiriting: b="))
# d=a!=b
# print(d)

# a=float(input("a sonini kiriting: a="))
# b=float(input("b sonini kiriting: b="))
# c=float(input("c sonini kiriting: c="))
# d=float(input("d sonini kiriting: d="))
# A1=a<b
# A3=c<d
# B1=A1==A3
# print(not(B1))

# A=float(input("A sonini kiriting: A="))
# B=float(input("B sonini kiriting: B="))
# C=float(input("C sonini kiriting: C="))
# a1=A>0
# a=a1==True
# a2=B>0
# b=a2==True
# a3=C>0
# c=a3==True
# c1=a1==a2 and a or a2==a3 and b or a3==a1 and c
# print(c1)


# A=float(input("A sonini kiriting: A="))
# B=float(input("B sonini kiriting: B="))
# C=float(input("C sonini kiriting: C="))
# a1=A==B
# a2=B==C
# a3=C==A
# c=a1==a2 and A==C or a2==a3 and A==B or a1==a3 and B==C
# print(c)


#                         # TARMOQLANUVCHI JARAYONLAR
# r=float(input("Son kiriting: r="))
# if r>5:
#     print("5 dan katta")
# else:
#     print("5 dan kichik")


# yil=int(input("Tug'ilgan yilingizni kiriting\n>>>"))
# yosh=2025-yil
# if yosh>25:
#     print("Kirishingiz mumkin")
#     if yosh>30:
#         print("Qarichilik, mayli kiroring")
#     else:
#         print("Yana ozgina qarib keling")
# else:
#     print("Kirish ta'qiqlanadi")

# yosh=int(input("Necha yoshdasiz?\n>>>"))
# yol=int(input("Shahardan tashqarigami?\nHA---> 1\nYo'q---> 0\n>>>"))
# if yosh<7:
#     print("tekin")
# if 7<yosh<65 and yol==0:
#     print("sizdan 1000 so'm")
# if 7<yosh<65 and yol==1:
#     print("sizdan 1300 so'm")
# if yosh>65 and yol==0:
#     print("sizdan 800 so'm")
# if yosh>65 and yol==1:
#     print("sizdan 1040 so'm")

# yosh=int(input("Yoshingizni kiriting:\n>>>"))
# if yosh<=6:
#     print("Salom, bolakay")
# elif yosh<=18:
#     print("Salom, o'smir")
# elif yosh<=55:
#     print("Salom, o'rtayosh")
# else:
#     print("Salom, bobo")

# # VAZIFA
# son=float(input("Sonni kiriting:"))
# if son==int and son>0 or son<0:
#     print(f"{son}---Butun son")
    
#     if son<0 and son%2==0:
#         print(f"{son}---Manfiy,juft son")

#     if son>0 and son%2==0:
#         print(f"{son}---Musbat,juft son")

#     if son%2==1 and son<0:
#         print(f"{son}---Manfiy,toq son")

#     if son%2==1 and son>0:
#         print(f"{son}---Musbat,toq son")

#     if son==0:
#         print(f"{son}---Nolga teng")
# else:
#     print(f"{son}---Kasr son")


# Yangi dars for sikli
# mevalar=["olma","anor","behi","nok"]
# for meva in mevalar:
#     print(f" Behruz {meva} yeysanmi?")

# kishilar=["Anvar","Qodir","Nodir","Sobir","Bobur"]
# for kishi in kishilar:
#         print(f"Hurmarli {kishi}, sizni to'yga taklif qilamiz!")

# for i in range(9):
#      print(i)
#      print(i**2)

# for son in range(5,15,4):   # (start,stop,step)
#     print(son**2+3)

# m=int(input("Boshlang'ich sonni kirititng:"))
# n=int(input("Tugash sonini kiriting: "))
# k=int(input("Qadamni kiriting: "))
# for son in range(m,n,k):
#     print(son)

# kishilar=[]
# k1=int(input("Siz erkakmisiz, ayolmisiz?\nHa-1 Yo'q-0"))
# k2=int(input("Siz erkakmisiz, ayolmisiz?\nHa-1 Yo'q-0"))
# k3=int(input("Siz erkakmisiz, ayolmisiz?\nHa-1 Yo'q-0"))
# if k1==1:
#     jins1=str("erkak")
# else:
#     jins1=str("ayol")
# if k2==1:
#     jins2=str("erkak")
# else:
#     jins2=str("ayol")
# if k3==1:
#     jins3=str("erkak")
# else:
#     jins3=str("ayol")
# m1=str(input(f"Agar {jins1} bo'lsangiz, ismingizni kiriting:\n>>>"))
# m2=str(input(f"Agar {jins2} bo'lsangiz, ismingizni kiriting:\n>>>"))
# m3=str(input(f"Agar {jins3} bo'lsangiz, ismingizni kiriting:\n>>>"))
# kishilar.append(m1)
# kishilar.append(m2)
# kishilar.append(m3)
# for kishi in kishilar:
#     print(f"Assalomu alaykum {kishi}, hush kelibsiz")

