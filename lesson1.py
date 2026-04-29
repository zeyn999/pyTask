# 2 plus 10 , vurulsun 3 , çıxılsın 12,  qüvvətdə  5 nəticəsini tapın


# print((((2+10)*3)-12)**5)



# lesson2



# a=int(input("eded daxil edin"));
# if a%3==0 :
#     print(f"{a} ededi 3 e bolunur")
# else:
#     print(f"{a} ededi 3e bolunmur")


# lesson 3

# a="cappucino"

# print(f'I don\'t need "{a}" or something else')

# lesson4

# Python sözündə z hərfinin olmadığını təsdiqləyən kod yazın


# a = "Python"

# print("z" in a)


# lesson 5


# ha yazısını 200 dəfə ekrana yazan kod hazırlayın

# a="ha";

# for i in range(200):
#     print(a)


# print("ha\n"*200)


# less6

# evezlik = 'Men'
# isim = "Python"
# feil = "oyrenirem"

# print(evezlik,isim,feil)



# 6-nın 3-ə bölünməsindən çıxan nəticənin tipini göstərin



# print(type(6/3))




# ulduzlamag



# kart = "5382173992019017"

# a= kart[8:].rjust(16,"*")

# print(a)

# kub tapmag

# num=15;
# result=(num%4)**3;

# print(result)


# roundedddddddddd

# rounded_num=256.91872;

# print(round(rounded_num, 2))
# print(round(rounded_num,-1))



# num="34";

# print(num.rjust(5,"0"))

# floaaattttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt

# x=float(input("float daxil edin"));

# if isinstance(x,float) :
    
#     result_round=round(x)

#     say=list(str(result_round));

#     print(len(say))
# else:
#     print("float olmalidir")


#      val=float (input("bura reqem daxil edin: "))

# result=len(str(int(val)))
# print(result)

# silemkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk
# strr="https://www.compar.az"

# result1=strr.lstrip("https://www.");
# print(result1.rstrip("az"));



# site=input('sayti daxil edin:')
# print(site.removeprefix('https://').removesuffix('.com').upper().replace('K','C'))

# bolunmeyennnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn
# x=int(input("bir eded daxil edin"));

# while x%7!=0 or x%3!=0 or x%8!=0:
#     x=int(input("3 7 ve 8e bolunen bir eded daxil edin: "));
# print(x)



# vesiqeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee

# vesiqe=(input("vesiqeni daxil edin"));

# while True :

#     if len(vesiqe)==10  or (vesiqe[:3]=="AZE" or vesiqe[:3]=="TUR") or vesiqe[7:].isdecimal():
#         print(vesiqe);
#         break
        
#     else:
#         print("yalnisdir")
#         vesiqe=input("yeniden daxil edin")



# kredittttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt


# bank_sistemi=int(input("reqem araligini daxil edin"));

# if bank_sistemi<2000 :
#     print("2000 den asagi kredit verilmir")
# elif bank_sistemi>2000 and bank_sistemi<=10000:
#     a=(bank_sistemi *5)//100;
#     result=a + bank_sistemi
#     print(result)
# elif bank_sistemi>10000 and bank_sistemi<=50000:
#     b=(bank_sistemi *4)//100;
#     result2=b + bank_sistemi
#     print(result2)
# elif bank_sistemi>50000 and bank_sistemi<=200000:
#     c=(bank_sistemi *3)//100;
#     result3=c + bank_sistemi
#     print(result3)
# elif bank_sistemi>200000 and bank_sistemi<=500000:
#     d=(bank_sistemi *2)//100;
#     result4=d + bank_sistemi
#     print(result4)
# else : 
#     print("500000den yuxari meblege kredit dusmur")


# code= input("kodunuzu daxil edin");
# big_herf=False;
# little_herf=False;
# digit=False

# for char in code :

# if  (8<=len(code)<=40)  and big_herf and little_herf and digit :
#     print(code);
# else :
#     print("girilen kod uygun deyil");






# 1den 100e qeder ededlerin toplami


# num=1;
# x=0;
# while num<=100 :
#     x+=num
#     num+=1;
# print(x) 

# 100000-dən aşağı doğru gedərək 9999-a bölünən ilk ədədi konsolda göstərin.

# num=100000;

# while num>0:
#     num-=1;
#     if(num%9999==0) :
#         print(num);
#         break
    

# word="Men her gun Python oyrenirem"
# saitler="aeiuo";
# result="";
# i=0;

# while i<len(word):
#     if word[i] not in saitler:
#         result+=word[i];
#     i+=1
# print(result)



# total=0

# for i in range(1,101) :
#     total+=i;
# print(total)
   



# for i in range(100000,0,-1):
#     if(i%9999==0):
#         print(i);
#         break




word='Men her gun Python oyrenirem';
saitler="aeiou"
result=""


# for i in range(len(word)) :
#     if word[i] not in saitler:
#         result+=word[i]


# print(result)
# print(result[::-1])

# saitlerrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr

# for i in range(len(word)):
#     if word[i] in saitler:
#         result+=word[i]
# print(len(result))




# word="salam menim adim elbrusdur";
# saitler="aeiou";

# result="";

# for i in range(len(word)) :
#     if word[i] not in saitler :
#         result+=word[i];
   
# print(result)


# ferma = ['at', 'qoyun', 'inek', 'at', 'inek', 'qoyun', 'at', 'at', 'keci'];

# result=ferma.index("keci");

# print(result)

# ferma.sort()
# print(ferma);
# ferma.remove("at");
# ferma.append("toyuq")
# ferma.insert(0,"keci")

# yari=len(ferma)//2;
# del ferma[yari:]
# print(ferma)


ferma = ['at', 'qoyun', 'inek', 'at', 'inek', 'qoyun', 'at', 'at', 'keci'];
ferm2=['at', 'qoyun', 'inek', 'inek', 'qoyun'];

# ferma.extend(ferm2);
# ferma.reverse()

# print(ferma);
# inek=ferma.count("inek");
# faiz=(ferma.count("inek")/(len(ferma)-1))*100
# print(faiz)
# print(inek)

# ferma3=ferma*3;
# print(ferma3)


# fermacp=ferma.copy();
# print(fermacp)
# ferma.clear();
# print(ferma)

# result = [0, 0]
# numbers = [10.2, -32, -5.45, 32, 7, 43, -24.06, -4, -6.33, 62]
# result2=0
# result3=0



# for i in numbers:
#     if  i<0:
#         result2+=i;
# result[1]=result2


# for i in numbers:
#     if i>0:
#         result3+=i
# result[0]=result3;
# print(result)


# inp=int(input("reqemleri daxil edin"));

# result=[int(i) for i in str(inp) if int(i)%2==1][::-1]
# print(result)



# r=[31, 38, 69, 83, 83, 56, 38, 41, 96, 48, 43, 60, 49, 47, 73, 60, 69, 96, 50, 74]

# rl=len(r)-1;
# print(rl)
# res=0
# for i in r:
#     res+=i
# ortalama=res/len(r)-1
# print(ortalama)


# result=[i for i in r if i<51]
# ortalama=((len(result)-1)*100)/len(r)-1

# print(ortalama)
# result2=[i for i in r if i>=80]

# ortalama2=((len(result2)-1)*100)/len(r)-1

# print(ortalama2)


# users = [
#     {'name': 'Akif', 'username': 'a456', 'password': '1234', 'blocked': False},
#     {'name': 'Senan', 'username': 'sm_ov', 'password': '5423s', 'blocked': False},
#     {'name': 'Kamal', 'username': 'km123', 'password': '34-kk-325', 'blocked': True}
# ]

# inp= input("ad daxil edin :");
# pas=input("sifreni gir")                                                                #<-----      #bura baxilmalidir basa dusmedim                                                  
# for i in users :
#     if i["username"]==inp:
#         if i["blocked"]:
#             print("bloklanmisan")
#         elif i["password"]!=pas:
#             print("sifre yalisdir")
#         else:
#             print(f"{i["name"]} xos geldin")
#         break
# else:
#     print("bele istifadeci yoxdur")




# username = input("Username daxil edin: ")
# password = input("Şifrəni daxil edin: ")

# for user in users:
#     if user["username"] == username:
#         if user["blocked"]:
#             print("Hesabınız bloklanıb!")
#         elif user["password"] != password:
#             print("Şifrə yanlışdır!")
#         else:
#             print(f"{user['name']}, xoş gəldin!")
#         break
# else:
#     print("Belə bir istifadəçi yoxdur!")



# user = { 
#     'name': 'Elnur',
#     'height': 179,
#     'phone': {
#         'model': 'Iphone',
#     },
#     'orders': ['book', 'mouse', 'mousepad']
# }

# user["height"]+=1
# user["phone"]["model"]="samsung"
# user.pop("name")
# user["orders"].pop(0)
# st="ball";
# user["orders"].insert(0,"ball")
# user["orders"].append("headphones")
# print(user)


# info = ["Resul", "Serifov", 35];
# info.pop(1);
# info[0]=" ".join(info[:2]);
# info.pop(1);
# info.append(25)


# info.pop(2)
# info[0] = " ".join(info[:2])
# info.pop(1)
# info.append(25)
# print(info)


# shop = {
# 					"t-shirt" : 59.00,
# 					"jeans" : 75.00,
# 					"sweatshirt" : 60.00, 
# 					"shoes" : 124.99, 
# 					"jacket" : 154.90
# 				}

# result={k:v-(v*15)/100 for k, v in shop.items() if v>70}
# print(result)


# user=input("mehsulun adini girin");
# result=shop.get(user,"none")
# print(result)
    
# shop["papaq"]=334
# shop.update({"corab":2})
# print(shop)

# res=len(shop);
# print(res)

# result={k:(v*30)/100+v for k, v in shop.items()}
# print(result)                                                           <----zor idi


# users = [
#     {'name': 'Akif', 'username': 'a456', 'password': '1234', 'blocked': False},
#     {'name': 'Senan', 'username': 'sm_ov', 'password': '5423s', 'blocked': False},
#     {'name': 'Kamal', 'username': 'km123', 'password': '34-kk-325', 'blocked': True}
# ]

# user=input("istifadeci adini girin")
# password=input("sifrenizi girin")

# for i in users:
#     if i["username"]==user:
#         if i["blocked"]:
#             print("siz blokdasiz")
#         elif i["password"]!=password:
#             print("sifre yalnisdir");
#         else:
#             print(f"{i["name"]} xos geldiniz")
#             break
# else:
#     print("bele istifadeci yoxdur");




# user = { 
#     'name': 'Elnur',
#     'height': 179,
#     'phone': {
#         'model': 'Iphone',
#     },
#     'orders': ['book', 'mouse', 'mousepad']
# }

# user["height"]+=1;
# user["phone"]["model"]="samsung";
# user.pop("name")
# user['orders'].pop(0)
# user["orders"].insert(0,"ball")
# user["orders"].append("headphone")
# print(user)

# info = ["Resul", "Serifov", 35]

# info.pop(2)
# info[0]=" ".join(info[:2])
# info.pop(1)
# info.append(25)

# print(info)


# shop = {
# 					"t-shirt" : 59.00,
# 					"jeans" : 75.00,
# 					"sweatshirt" : 60.00, 
# 					"shoes" : 124.99, 
# 					"jacket" : 154.90
# 				}

# # user=input("mehsulu daxil edin");
# # mehsul=shop.get(user,"none")
# # print(mehsul)
# shop.update({"corab":3})
# shop.update({"kofta":60})
# print(shop)
# print(len(shop))

# result={k:v+(v*30)/100 for k, v in shop.items() }

# print(result)



# user=input("giris: ")
# ayirma=user.split(" ",1)
# cevirme=int(user[0])
# hisse=user[1]
# result=" ".join(cevirme*hisse)
# print(result)


# inp=input("")
# sozler=inp.split()
# result=" ".join([i[::-1] for i in sozler])
# print(result)

# vals=[2384, 12385, 13226, 653, 12362423]

# result={k:len(str(k)) for k in vals}
# print(result)

# result=[i*3 for i in range(-100,100) if i%7==0]
# print(result)


# user_info = {
#     'firstname': 'Elvin',
#     'lastname': 'Huseynov',
#     'username': 'elivin_h_ov',
#     'password': '12345',
#     'birthday': '19-08-1997'
# }
# melumat=input()

# result={h.strip().split(" ",1)[0]:h.strip().split(" ",1)[1] for h in melumat.split(",") }
# user_info.update(result)
# print(user_info)


# liste=[1,-19,23,45,6,-4,-7,-19]

# dicty={i:"musbet" if i>0 else "menfi" for i in liste }
# print(dicty)

# animal = input('Ferma admin paneline xos geldiniz. Axtardiginiz heyvani daxil edin: ')
# farm = ('inek', 'keci', 'at', 'at', 'at', 'keci', 'at', 'qoyun', 'at', 'keci', 'at', 'toyuq', 'inek', 'keci', 'at', 'toyuq', 'inek', 'toyuq', 'inek', 'toyuq', 'keci', 'toyuq', 'qoyun', 'keci', 'keci', 'qoyun', 'at', 'qoyun', 'inek', 'at', 'keci', 'qoyun', 'inek', 'keci', 'qoyun', 'inek', 'toyuq', 'at', 'toyuq', 'keci', 'inek', 'toyuq', 'at', 'toyuq', 'at', 'keci', 'qoyun', 'keci', 'keci', 'inek')
# qiymetler = {'at': 1200, 'inek': 900, 'toyuq': 50, 'keci': 300, 'qoyun': 150}
# faiz=(farm.count(animal)*100)/len(farm)
# text = f"""
# Axtarilan Heyvan: {animal.capitalize()}
# Fermadaki {animal} sayi:  {farm.count(animal)}
# Diger heyvanlara olan faizi: {faiz:%}
# {animal} umumi qiymeti: {qiymetler.get(animal)} AZN
# """
# print(text)







## For Practice

# 1. Girilen stringlərin ilk hərfini böyüdüb, birləşdirən bir funksiya hazırlayın.
# `upunion('birlesmis', 'milletler', 'teskilati') => 'BMT'`
# 2. Girilen stringi qeyd edilen sekilde deyisen bir funksiya hazirlayin
# `chstr('Kitabi sehve-sehve oxumalisan ki, orgenesen', sehve='sehife', orgen='oyren') => 'Kitabi sehife-sehife oxumalisan ki, oyrenesen'`
# 3. Birinci argument ilk qiyməti, ikinci argument isə yeni qiyməti göstərir. Yeni qiymətin ilkindən neçə faiz fərqləndiyini print edən funksiya düzəldin.
# `find_percent(200, 60) # output: qiymet 70% azalmisdir` 
# `find_percent(100, 150) # output: qiymet 50% artmisdir`
# 4. Girilən listin ən böyük ədədindən ən kiçiyini çıxarıb, nəticə verən bir funksiya hazırlayın.
# `big_dif_sml([6, 3, 8, 9, 2]) => 7` # en  boyuk 9, en kicik 2
# 5. üç rəqəmli ədədləri sözə çevirən bir funksiya hazırlayın. Örnək output:
# `eded_cevir(658) => altı yüz əlli səkkiz`
# 6. Verilmiş ədədləri tərsinə çevirib toplayan bir funksiya hazırlayın
    
#     ```python
#     # print(get_reversed_sum(123, 567, 562, ...))
#     # result: 1351
#     ```




# def sozler(*args):
#     result=""
#     for i in args:
        
        
#         result+=i[0].strip()
#     return result
       

         
            


# print(sozler("birlesmis","milletler","teskilati"))

# def chstr(metn, **kwargs):
#     for k,v in kwargs.items():
#         metn=metn.replace(k,v)
#     return metn


# print(chstr('Kitabi sehve-sehve oxumalisan ki, orgenesen', sehve='sehife', orgen='oyren'))



# def qiymet(*args):
#     result= (args[0]-args[1])/args[0]*100;
#     return f"qiymet {result}% azalmisdir"
# print(qiymet(100,20))


# def boyuy_kiciy(*args):
#     boyuk=max(args)
#     kicik=min(args)
#     return boyuk-kicik
# print(boyuy_kiciy(*[2,3,4,5,6,7]))



# from num2words import num2words

# print(num2words(42, lang='az'))  
# print(num2words(100, lang='en'))



# def ters(*args):
#     result=0
#     for i in args:
#         tersh=int(str(i)[::-1])
#         result+=tersh
#     return result
# print(ters(300,500,100))



# F=lambda m,a:m*a;

# print(F(5,4))

# a=lambda v,t:v/t if v==10 and t==5 else "duzgun reqem gir"

# print(a(10,5))

# Rz=lambda *args:sum(args)

# print(Rz(1,2,3,4,5,6))

# s=lambda a,t:(a*t**2)/2

# print(s(5,2))

e=lambda m,g,h:m*g*h
print(e(1,2,3))


v=lambda s,t:s/t
w=lambda F,s:F*s
T=lambda f:1/f
E=lambda m,v:(m*v**2)/2
p=lambda f,s:f/s
    








        









        




        






    
    
    





 







    

    

    
