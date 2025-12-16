# #    1-qism (jadval)
# a=True
# b=False
# javoblar=[]
# q1=(a and b) or not(a)
# q2=(a or b) and b
# q3=(a or b) and not(b)
# q4=not(a or b) and b
# q5=(not(a) or b) and b
# q6=(not(a) or not(b)) and b
# q7=(not(a) or not(b)) and not(b)
# q8=not((a or b) and b)
# q9=(a and b) or not(b)
# q10=(not(a) and not(b)) or not(b)
# q11=(a or b) and (a and b)
# q12=(not(a) or b) and (a and not(b))
# q13=(a or b) and (not(a) and not(b))
# q14=(not(a) or not(b)) and (a and b)
# q15=not(a or b) and not(a and b)
# q16=not(not(a) or not(a)) and not(a and b)
# q17=not(not(a or b) and not(a and b))
# q18=not(a and b) or not(a and b)
# q19=not(not(a) or not(b)) and not(a or b)
# q20=not(not(a and b) and not(a or b))
# javoblar.append(q1) 
# javoblar.append(q2)
# javoblar.append(q3)
# javoblar.append(q4)
# javoblar.append(q5)
# javoblar.append(q6)
# javoblar.append(q7)
# javoblar.append(q8)
# javoblar.append(q9)
# javoblar.append(q10)
# javoblar.append(q11)
# javoblar.append(q12)
# javoblar.append(q13)
# javoblar.append(q14)
# javoblar.append(q15)
# javoblar.append(q16)
# javoblar.append(q17)
# javoblar.append(q18)
# javoblar.append(q19)
# javoblar.append(q20)
# print("Barcha javoblar:")
# for c in javoblar:
#     print(f">>> {c}")

#                      2-qism (3-4-5-6-7-misollar)

# son=float(input("Istalgan sonni kiriting:\n>>>"))
# a=(son/10)>1 or (son/10)==0 
# b=(son%2)==0
# c=a and b
# print(f"Natija: {c}")

# son=float(input("Istalgan sonni kiriting:\n>>>"))
# a=(son/100)>1 or (son/100)==0
# b=(son%2)==1 
# c=a and b
# print(f"Natija: {c}")

# A=int(input("A sonini kiriting: A="))
# B=int(input("B sonini kiriting: B="))
# C=int(input("C sonini kiriting: C="))
# a1=A==B
# a2=B==C
# a3=C==A
# c=a1==a2 and A==C or a2==a3 and A==B or a1==a3 and B==C
# print(c)

# A=int(input("A sonini kiriting: A="))
# B=int(input("B sonini kiriting: B="))
# C=int(input("C sonini kiriting: C="))
# a=(A>0 and B<0) or (A<0 and B>0)
# b=B==-A or A==-B
# c=(B<0 and C>0) or (B>0 and C<0)
# d=B==-C or C==-B
# e=(C<0 and A>0) or (C>0 and A<0)
# f=C==-A or A==-C
# j1=(a and b)  or (c and b) or (e and f)
# print(f"Natija: {j1}")

                                   # Oxirgi misol CORRECT
# son=float(input("To'rt xonali son kiriting:\n>>>"))
# xona1=son//1000
# xona2=(son-xona1*1000)//100
# xona3=(son-xona1*1000-xona2*100)//10
# xona4=(son-xona1*1000-xona2*100-xona3*10)
# s1=xona1!=xona2 or xona1!=xona3 or xona1!=xona4 or xona2!=xona3 or xona2!=xona4 or xona3!=xona4
# print(s1)

# import math
# x=float(input("x ni kiriting: x="))
# a=float(input("a ni kiriting: a="))
# y=((pow((x+a),0.5))/(math.sin(x)+abs(x)))-abs((math.log(x,a))/(pow((x+a),0.5)))
# print(y)

                                        ##### 2-vazifa #####
        ########## alohida alohida ifodalarni topib sorted min max sum larni qilish ok ############
# import math
# a=float(input("a ni kiriting: a="))
# b=float(input("b ni kiriting: b="))
# c=float(input("c ni kiriting: c="))
# x=float(input("x ni kiriting: x="))
# t=float(input("t ni kiriting: t="))
# f1=(1+pow(x,4))/(math.sin(x)+abs(x))
# f2=math.tan(x)
# y1=f1-f2    # 1-misol
# f3=(a*pow(x,2)-b*x+c)/abs(x)
# f4=abs((x-t)/(pow((x+a),0.5)))
# y2=f3-f4    # 2-misol
# f5=(2)/abs(a*pow(x,2)-b*x+c)
# y3=f5-f4    # 3-misol
# f6=(pow((x+a),0.5))/(math.sin(x)+abs(x))
# f7=1
# f8=pow(x,4)
# y4=f6-f7+f8 # 4-misol
# f9=a*pow(x,2)
# f10=b*x
# f11=c
# y5=f6-f9-f10+f11   # 5-misol
# f12=abs((math.log(x,a))/(pow((x+a),0.5)))
# y6=f9-f10-f11-f12  # 6-misol
# y7=f6-f12   # 7-misol
# f13=math.pi
# f14=3*x
# y8=f13-f14-f6  # 8-misol
# y9=f13-f14-f12 # 9-misol
# y10=f13-f9-f10+f11-f6  # 10-misol
# ifodalar=[f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,y1,y2,y3,y4,y5,y6,y7,y8,y9,y10]
# qismlar=[f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14]
# javoblar=[y1,y2,y3,y4,y5,y6,y7,y8,y9,y10]
# print(f"Misol qismlari va javoblari orasidagi maksimum qiymat: {max(ifodalar)}\nMisol qismlari va javoblari orasidagi minimum qiymat: {min(ifodalar)}\nMisol qismlari va javoblari qiymatlari yig'indisi: {sum(ifodalar)}\nMisol qismlari orasidagi maksimum qiymat: {max(qismlar)}\nMisol qismlari orasidagi minimum qiymat: {min(qismlar)}\nMisol qismlari qiymatlari yig'indisi: {sum(qismlar)}\nMisol javoblari orasidagi maksimum qiymat: {max(javoblar)}\nMisol javoblari orasidagi minimum qiymat: {min(javoblar)}\nMisol javoblari qiymatlari yig'indisi: {sum(javoblar)}")
# # VAZIFA TAYYOR {{tugadi ----03.11.2025----}}




# #------------------------- Avtobusdagi holat: 7 yoshgacha tekin, 7-65 normal narx 65 dan katta chegirma, shahar tashqarisiga barchaga qimmat---------------------------                                          
# chipta=float(input("Chipta narxini kiriting: "))
# yosh=int(input("Yoshingizni kiriting: "))
# chegirma=float(input(f"{yosh} yoshliklar uchun chegirma( % larda): "))
# manzil=int(input("Shahar tashqarisigami? ha=1 yo'q=0\n>>>"))
# if yosh<=7:
#     print("Chipta tekin")

# elif 7<yosh<=65 and manzil==1:
#     oshirma=float(input("Shahar tashqarisiga necha foiz qimmat?\n>>>"))
#     print(f"Chipta narxi: {chipta+chipta*(oshirma/100)} so'm")

# elif 7<yosh<=65 and manzil==0:
#     print(f"Chipta narxi: {chipta} so'm")

# elif yosh>65 and manzil==1:
#     oshirma=float(input("Shahar tashqarisiga necha foiz qimmat?\n>>>"))
#     print(f"Chipta narxi: {chipta+chipta*(oshirma/100)-chipta*(chegirma/100)}")
# elif yosh>65 and manzil==0:
#     print(f"Chipta narxi: {chipta-(chipta*(chegirma/100))}")
#  #OK

# #------------------------------Misol va Masalalar----------------------------------#
# a=int(input("a sonini kiriting: a="))
# b=int(input("b sonini kiriting: b="))
# c=int(input("c sonini kiriting: c="))
# if a==b:
#     if c>a:
#        print("3-tartib")
#     else:
#         print("1-tartib")
# if a==c:
#     if b>a:
#        print("3-tartib")
#     else:
#         print("1-tartib")
# if b==c:
#     if a>b:
#        print("3-tartib")
#     else:
#         print("1-tartib")
# 1-masala OK

# a=int(input("a sonini kiriting: a="))
# b=int(input("b sonini kiriting: b="))
# c=int(input("c sonini kiriting: c="))
# d=int(input("d sonini kiriting: d="))
# if a==b==c:
#     if d>a:
#         print(f"{d} son 4-tartibda")  
#     else:
#         print(f"{d} son 1-tartibda")

# if a==b==d:
#     if c>a:
#         print(f"{c} son 4-tartibda")
#     else:
#         print(f"{c} son 1-tartibda")
# if a==c==d:
#     if b>a:
#         print(f"{b} son 4-tartibda")
#     else:
#         print(f"{b} son 1-tartibda")
# if b==c==d:
#     if a>b:
#         print(f"{a} son 4-tartibda")
#     else:
#         print(f"{a} son 4-tartibda")
# # 2-masala OK

# A=float(input("A nuqtani kiriting: A="))
# B=float(input("B nuqtani kiriting: B="))
# C=float(input("C nuqtani kiriting: C="))
# if B>C>A:
#         print(f"Eng yaqin nuqta: {C}\nMasofa: {abs(C-A)}") 

# if B>A>C and B-A>C-A:
#         print(f"Eng yaqin nuqta: {C}\nMasofa: {abs(C-A)}") 
# if B>A>C and B-A<C-A:
#         print(f"Eng yaqin nuqta: {B}\nMasofa: {abs(B-A)}")

# if A>B>C:
#         print(f"Eng yaqin nuqta: {B}\nMasofa: {abs(A-B)}") 

# if B<C<A:
#         print(f"Eng yaqin nuqta: {C}\nMasofa: {abs(C-A)}") 

# if B<A<C and B-A<C-A:
#         print(f"Eng yaqin nuqta: {C}\nMasofa: {abs(C-A)}") 
# if B<A<C and B-A>C-A:
#         print(f"Eng yaqin nuqta: {B}\nMasofa: {abs(B-A)}")

# if A<B<C:
#         print(f"Eng yaqin nuqta: {B}\nMasofa: {abs(A-B)}") 
# # 3-misol OK

# A=int(input("A sonni kiriting: A="))
# B=int(input("B sonni kiriting: B="))
# if A!=B:
#     print(f"A va B ni yangi qiymati: {A+B}")
# if A==B:
#     print(f"A va B ning yangi qiymati: 0")
# # 4-masala OK

# a=int(input("a sonini kiriting: a="))
# b=int(input("b sonini kiriting: b="))
# c=int(input("c sonini kiriting: c="))
# if a>b>c or a<b<c:
#     print(b)
# if a>c>b or a<c<b:
#     print(c)
# if c>a>b or c<a<b:
#     print(a)
# # 5-masala OK

# a=int(input("a sonini kiriting: a="))
# b=int(input("b sonini kiriting: b="))
# c=int(input("c sonini kiriting: c="))
# if a+b>a+c and b+c:
#     print(a,b)
# if a+c>a+b and b+c:
#     print(a,c)
# if b+c>a+c and b+a:
#     print(b,c)
# # 6-masala OK

# x=int(input("x koordinatani kiriting: x="))
# y=int(input("y koordinatani kiriting: y="))
# if x==0 and y==0:
#     print(0)
# if x==0 and y!=0:
#     print(2)
# if x!=0 and y==0:
#     print(1)
# if x!=0 and y!=0:
#     print(3)
# # 7-masala OK    

x=int(input("x koordinatani kiriting: x="))
y=int(input("y koordinatani kiriting: y="))
if x>0 and y>0:
    print("I chorak")
if x>0 and y<0:
    print("IV chorak")
if x<0 and y>0:
    print("II chorak")
if x<0 and y<0:
    print("III chorak")
# 8-masala OK

# x1=float(input("x1 koordinatani kiriting: x1="))
# y1=float(input("y1 koordinatani kiriting: y1="))
# x2=float(input("x2 koordinatani kiriting: x2="))
# y2=float(input("y2 koordinatani kiriting: y2="))
# x3=float(input("x3 koordinatani kiriting: x3="))
# y3=float(input("y3 koordinatani kiriting: y3="))
# masofa=pow(pow(x2-x1,2)+pow(y2-y1,2),0.5)
# x4=x3-masofa
# y4=y3-masofa
# print(x4,y4)
# # 9-masala OK

# import math
# x=float(input("X sonini kiriting: X="))
# if x>0:
#     print(2*math.sin(x))
# if x<=0:
#     print(x-6)
# # 10-masala OK

# x=float(input("X sonini kiriting: X="))
# if x<-2 or x>2:
#     print(2*x)
# else:
#     print(-3*x)
# # 11-masala OK

# x=float(input("X sonini kiriting: X="))
# if x<=0:
#     print(-x)
# if 0<x<2:
#     print(pow(x,2))
# if x>=2:
#     print(4)
# # 12-masala OK

# import math
# x=float(input("X sonini kiriting: X="))
# if x<0:
#     print(0)
# elif (x%2==0) or x%2<1:
#     print(1)
# elif (x%2==1) or x%2<2:
#     print(-1)
# 13-masala OK

# yil=int(input("Yilni kirting: "))
# if yil%4==0 and yil%100!=0:
#     print("Bu yil 366 kunlik")
# elif yil%100==0 and yil%400==0:
#     print("Bu yil 366 kunlik")
# else:
#     print("Bu yil 365 kunlik")    
# # 14-masala OK

# son=float(input("Sonni kiriting:"))
# if (son%2==0 or son%2==1) and (son>0 or son<0):
    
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
# elif (son%2!=0 or son%2!=1) and (son>0 or son<0):
#     print(f"{son}---Kasr son")
# # 15-masala OK

# a=int(input("1-1000 gacha bo'lgan sonni kiriting: "
# a=int(input("1-1000 gacha bo'lgan sonni kiriting: "))
# if a in range(1,1000):
#     if 1<=a//100<100 and a%2==0:
#         print("Bu son 3 xonali juft son")))
# if a in range(1,1000):
#     if 1<=a//100<100 and a%2==0:
#         print("Bu son 3 xonali juft son")
#     elif 1<=a//100<100 and a%2==1:
#         print("Bu son 3 xonali toq son")
#     elif 0<=a//10<10 and a%2==0:
#         print("Bu son 2 xonali juft son")
#     elif 0<=a//10<10 and a%2==1:
#         print("Bu son 2 xonali toq son")
# else:
#     print("Xato sonni kiritdingiz")
# # 16-masala OK

#=============================================================================================================================================================================================================================================================================#


# Taklifnoma tayyorlash, 5 ta ishtirokchi uchun va bu yerda ayollar hamda erkaklar va ularning 3 yosh toifasi uchun alohida bo'lsin 
# odamlar=["Anvar","Toxir","Xolid","Davron","Murod"]
# odamlar2=["Anora","Umida","Xolida","Dilfuza","Mohinur"]
# for odam in odamlar:
#     yosh=(int(input(f"Hurmatli {odam} necha yoshdasiz?\n>>>")))
#     if yosh<=7:
#         print(f"{odam} siz kichiklar bazmiga kirasiz\n/////////////////////////////////////////////////////////")
#     elif 7<yosh<=65:
#         print(f"{odam} siz o'rtayoshlilar bazmiga kirasiz\n/////////////////////////////////////////////////////////")
#     elif yosh>65:
#         print(f"{odam} siz kattalar bazmiga kirasiz\n/////////////////////////////////////////////////////////")

# for odam2 in odamlar2:
#     yosh=(int(input(f"Hurmatli {odam2} necha yoshdasiz?\n>>>")))
#     if yosh<=7:
#         print(f"{odam2} siz kichiklar bazmiga kirasiz\n/////////////////////////////////////////////////////////")
#     elif 7<yosh<=65:
#         print(f"{odam2} siz o'rtayoshlilar bazmiga kirasiz\n/////////////////////////////////////////////////////////")
#     elif yosh>65:
#         print(f"{odam2} siz kattalar bazmiga kirasiz\n/////////////////////////////////////////////////////////")


# # Masalalar
# 1-misol
# A=int(input("A sonini kiriting: A="))
# B=int(input("B sonini kiriting: B="))
# S=0
# for i in range(A,B+1):
#     S=S+i**2
# print(S)

# 2-misol
# n=int(input("N sonini kiriting: N="))
# S=0
# if n>0:
#     for b in range(1,n+1):
#         S=S+(1/b)
# print(S)
# if n<=0:
#     print("Xato qiymat kiritildi!")

# 3-misol
# n=int(input("N sonini kiriting: N="))
# S=0
# if n>0:
#     for i in range(n,2*n+1):
#         S=S+i**2
#     print(S)
# else:
#    print("Xato qiymat kiritildi!")

# 4-misol
# n=int(input("N sonini kiriting: N="))
# S=1
# if n>0:
#     for i in range(1,n+1):
#         S=S*(1+0.1*i)
#     print(S)
# else:
#     print("Xato qiymat kiritildi!")

# 5-misol
# n=int(input("N sonini kiriting: N="))
# S=0
# if n>0:
#     for i in range(1,n+1):
#         S=S+pow((-1),i+1)*(1+0.1*i)
# print(S)

# 6-misol
# n=int(input("N sonini kiriting: N="))
# S=0
# for i in range(1,n+1):
#     S=S+(i*2-1)
#     print(S) 


