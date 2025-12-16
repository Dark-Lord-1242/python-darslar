#1-kun Python o'rganish 25.09.2025 Anvar Narzullayev

#print ("Hello World!") 
#a="Go mlbb"
#b=24 
#c="da"
#print (a,b,c)
             # f stringni qo'llash
#ism="James"
#fam="Bond"
#ism_sharif=f"{ism} {fam}"
#print (ism_sharif)
#print (f"Salom mening ismim {ism}.{ism_sharif}")
     #bo'shliq qoldirish, qator tashlash
#print ("Hello \t World")
#print ("Hello \nWorld")
    #har xil metodlar .upper() .title() .capitalize()
#ism="dark"
#fam="lord"
#nickname=f"{ism} {fam}"
#print((nickname).capitalize())
    #har xil metodlar 2-qism
#fruit="       olma        "
#print("Anvar",fruit.strip(),"yeydi")
#rint("Anvar",fruit.rstrip(),"yeydi")
#print("Anvar",fruit.lstrip(),"yeydi")
#print("Anvar",fruit,"yeydi")
     # input
#ism=input("Ismingiz nima?\n>>>>>")
#print("Assalomu alaykum",ism.title())
#a=input("a ni kiriting=")
#b=input("b ni kiriting=")
#c=input("c ni kiritng=")
#int=(a,b,c)
#print(a*b*c)
                  # laborotoriya Dasturlash 26/09/2025
# y=a*x+b^c-(2*a)/(4*b-2*n)
#a=float(input("a ni kiriting ="))
#x=float(input("x ni kiriting ="))
#b=float(input("b ni kiriting ="))
#c=float(input("c ni kiriting ="))
#t=float(input("t ni kiriting ="))
#print(2/(abs(a*pow(x,2)-b*x+c))-abs((x-t)/(pow((x+a),(1/2)))))
#print(f"Maksimal qiymat {max(a,b,x,t,c)}")
#print(f"Minimal qiymat {min(a,b,x,t,c)}")
#l=(a,c,x,t,b)
#print(f"Yig'indi {sum(l)}")
                #tugadi

                #2-dars 29/09/2025 Python o'rganish Anvar Narzullayev 
#a=12
#b=23.4
#print(type(a))
#print(type(b))
          
#t_yil=input("Tug'ilgan yilingizni kiriting--->")
#yosh= 2025-int(t_yil)
#print("Siz",yosh,"yoshdasiz")
              #Amaliy ish
#ism=input("Ismingizni kiriting:")
#fam=input("Familiyangizni kiriting:")
#o_i=input("Sharifingizni kiriting:")
#univer=input("Ta'lim muassasangizni kiriting:")
#yil=input("Tug'ilgan yilingizni kiriting:")
#yosh=2025-int(yil)
#print(ism,fam,o_i,univer,"ning 1-kurs talabasi",f"{yosh} yoshda")
                   #Dasturlash Labarotoriya 2-dars
#import math
#a=float(input("a="))
#b=float(input("b="))
#c=float(input("c="))
#x=float(input("x="))
#ok=(180/math.pi)
#misol_1=(x+a)/abs(math.sin(b*ok)+c)+math.sqrt(math.sin(x*ok)+b)
#misol_2=(math.log(10,x)+b)/(c+a*math.sin(b*ok))+math.cos(x*ok)
#misol_3=(math.sqrt(math.sin(x*ok)**2+pow(b,3)))/(math.tan((x+pow(b,3)/b)*ok)+(pow(x,3)+c)/b)+pow((math.sin(a*ok)*math.tan(c*ok)),(1/4))
#print(f"1-misol javobi --->{misol_1},")
#print(f"2-misol javobi --->{misol_2},")
#print(f"3-misol javobi --->{misol_3},")
            #------------->>>>>>Vazifa Robocontest.com da 3 tadan topshiriq<<<<<<<---------------#
                             # Anvar Narzullyev python o'rganish 3-kun
#import math
#a=float(input("a ni kiriting="))
#b=float(input("b ni kiriting="))
#c=float(input("c ni kiriting="))
#x=float(input("x ni kiriting="))
#ok=(180/math.pi)
#misol_1=(math.sin(a*ok)/math.cos(a*ok))-pow((pow(math.log(10,c),b)*(b-c)),(1/4))
#print(misol_1)
                      #lists o'rganildi_/
#mlbb=["obsidia","roger","lesley","global No_1","1 hit",99999999999999999, "crit damage"]
#a=mlbb[2].title()
#b=mlbb[3].upper()
#c=mlbb[4]
#d=mlbb[5]
#e=mlbb[6].upper()
#f="better than"
#del mlbb[6]
#print(a,b,c,d,e,f,mlbb[0],"and",mlbb[1])

             #Robocontest.uz
#a=int(input("a ni kiriting, a="))
#b=int(input("b ni kiriting, b="))
#print("Javob--->",a+b)

#a=int(input("a="))
#b=int(input("b="))
#if a>b:
#    x="a>b"
#    print(x)
#elif a<b:
#    y="a<b"
#    print(y)
#else:
#    c="a=b"
#    print(c)

                          #Dasturlash Labarotoriya
#a=float(input("a="))
#if a%2==0:
#    print("juft")
#    if a==0:
#        print("emas \ntoq ham emas")
#else:
#    print("toq")

                             #Kvadrat tenglama
#a=float(input("a ni kiriting, a="))
#b=float(input("b ni kiriting, b="))
#c=float(input("c ni kiriting, c="))
#y=pow(b,2)-4*a*c
#ok=-b/2*a
#ok_1=(-b-pow(y,(1/2)))/2*a
#ok_2=(-b+pow(y,(1/2)))/2*a
#if y<0:
#   print("yechim yo'q")
#if y>0:
#    x1=ok_2
#    x2=ok_1
#    print(f"x1={x1},x2={x2}")
#else: y
#print(ok)
                               #Bikvadrat tenglama
#import math
#a=float(input("a ni kiriting, a="))
#b=float(input("b ni kiriting, b="))
#c=float(input("c ni kiriting, c="))
#D=pow(b,2)-4*a*c
#ok=-b/2*a
#ok_1=(-b-pow(D,(1/2)))/2*a
#ok_2=(-b+pow(D,(1/2)))/2*a
#x3=(ok_2)**(1/2)
#x4=(ok_2)**(1/2)
#x1=(ok_1)**(1/2)
#x2=(ok_1)**(1/2)
#if a==0:
#    print("yechim yo'q")
#else:
#    if D<0:
#        print("yechim yo'q")
#    else:
#        if D==0:
#            if ok<0:
#                print("yechim yo'q")
#            else:
#                if ok==0:
#                    print("x=0")
#                else:
#                    print("x=R")
#        else:
#            if ok_2<0:
#                print("yechim yo'q")
#            else:
#                print(f"x1={x1},x2={x2}")
#        if ok_1<0:
#            print("yechim yo'q")
#        else:
#           print(f"x3={x3},x4={x4}")       
                           #Цикл хакида
#sonlar=list(range(1,11))
#for son in sonlar:
#    print(f"{son} ning kvadrati, {son**2} ga teng")
 
#sonlar=list(range(11))
#sonalar_kvadrati=[]
#for son in sonlar:
#    sonalar_kvadrati.append(son**2)
#print(sonalar_kvadrati)  


#meva=[]
#print("5 ta meva kiriting")
#for n in range(5):
#    meva.append(input(f"{n+1}-mevani kiriting:"))
#print(meva[1])

#avtolar=['audi','bmw','ferrari','volvo','honda']
#for avto in avtolar:
#    if avto=='bmw':
#        print(avto.upper())
#    else:
#        print(avto.title())
  