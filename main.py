def yigindi(son1:int, son2:int, son3:int) -> int:
 return son1 + son2 + son3
print(yigindi(5, 10 , 15))
2
def soz(matn:str) -> str:
 return matn
print(soz("salom dunyo").upper())

3
def kvadrat(son: float) -> float:
    return son * son
print(kvadrat(5)) 
4
def salom(ism: str) -> str:
    return f"Salom, {ism}!"

print(salom("Ali"))
5
def eng_katta(son1: int, son2: int, son3: int) -> int:
    return max(son1, son2, son3)
print(eng_katta(10, 20, 15))    
6
def argument(son1: int, son2: int, son3: int) -> int:
    return son1 * son2 * son3
print(argument(2, 3, 4))    
7
def kupaytma(*args) -> float:
    natija=1
    for son in args:
        natija * son
        return natija
print(kupaytma(2,6,7,9))
8
def familya(**kwargs):
    return kwargs
print(familya(ism="Ali", familya="Valiyev", yosh=25))
9
def juft_sonlar(*args) -> list:
    juftlar=[]
    for son in args:
        if son % 2 == 0:
            juftlar.append(son)
    return juftlar
print(juft_sonlar(1,2,3,4,5,6,7,8,9,10))
10
def eng_kichik(*args) -> int:
    return min(args)
print(eng_kichik(10,5,3,8,2))    
11
def matn_uzunligi(matn: str) -> int:
    return len(matn)
print(matn_uzunligi("Salom dunyo"))
12
def stringlar(*args)-> str:
    return max(args)
print(stringlar("salom , salo"))    
13
def talaba_haqida(**kvargs)->str:
    for i in kvargs:
        print(kvargs[i],end=" ")    
talaba_haqida(ism="Vali",yosh=20,fakultet="Informatika",baho=2) 
print(talaba_haqida)
14
def urtacha(son1: int, son2: int, son3: int)-> float:
    res=(son1+son2+son3)/3
    return res
print(urtacha(2,3,4))    
15
son=1
def faktoryal(son: int)-> int:
 for faktoryal in range(1, son + 1):
    return son * faktoryal
    if son > 1:
        print(son)
    else:
            return 1
print(faktoryal(5))
16
def teskari(matn: str)->str:
    return matn[::-1]
print(teskari("salom dunyo"))   
18
def katta_son(*args):
    return max(args)
print(katta_son(1,2,3,44,55,43,34,88))    

19 
def nimadir(**kwargs):
    for key in kwargs.keys():
        print(kwargs[key],end=" ")


nimadir(son=6,ism="Lasha",familya="Alyosha",rang="rigger",yosh=9)
print(nimadir)

son=1
def raqam(son1: int, son2: int, son3:int)->int:
    for i in range(1+son+1):
        return i
print(raqam(1,2,3))

 def juft_sonlar(*args) -> list:
    juftlar=[]
    for son in args:
        if son % 2 == 0:
            juftlar.append(son)
    return juftlar
print(juft_sonlar(1,2,3,4,5,6,7,8,9,10))

def args_matn(*args)->str:
     return max(args, key=len) 
print(args_matn("salom","dunyo","python","programming"))
    
def mahsulot_narxi(**kwargs)-> str:
    jami=0
    for narx in kwargs.values():
        jami + narx
    return f"Jami narx: {jami} so'm"
print(mahsulot_narxi(olma=5000, banan=7000, uzum=6000))    

def ichki_funksiya(son1: int)-> int:
    def kopaytirish(a: int)-> int:
        return a * 2
    return kopaytirish(son1) *2
print(ichki_funksiya(5))

def nested_funksiya(matn: str)-> str:
    def katta_harf(matn1: str)-> str:
        return matn1.upper()
    return katta_harf(matn)
print(nested_funksiya("salom dunyo")) 

def args_urtacha(*args)-> float:
    return sum(args)/len(args)
print(args_urtacha(2,4,6,8,10))    

def musbat_son(*args):
    musbatlar=[]
    for i in args:
        if i > 0:
            musbatlar.append(i)
    return musbatlar
print(musbat_son(-5, 3, -2, 8, 0, -1, 4))

def unli_harflar(matn: str)-> int:
    unli="aeiouAEIOU"
    count=0
    for harf in matn:
        if harf in unli:
            count += 1
    return count
print(unli_harflar("Salom dunyo"))

foyda=input("ismingizni kiriting: ")
foyda2=input("familyangizni kiriting: ")
foyda3=int(input("yoshingizni kiriting: "))
def foy_malumoti(ism: str, familya: str, yosh: int)-> str:
    return f"Talabaning ismi: {ism}, familyasi: {familya}, yoshi: {yosh} yosh."
print(foy_malumoti(foyda, foyda2, foyda3))

def tub_son(son: int) -> bool:
    if son < 2:
        return False
    for i in range(2, int(son**0.5) + 1):
        if son % i == 0:
            return False
    return True
print(tub_son(11))

def tartiblangan_royxat(*args) -> list:
    return sorted(args)
print(tartiblangan_royxat(5, 2, 9, 1, 7))

def suzlarni_ajratish(matn: str) -> list:
    return matn.split()
print(suzlarni_ajratish("Salom dunyo, Python dasturlash tili!"))

def talaba_baholarining_ortacha(baho1: float, baho2: float, baho3: float) -> float:
    return (baho1 + baho2 + baho3) / 3
print(talaba_baholarining_ortacha(85.5, 90.0, 78.5))

def string_bilan_qaytairish(matn: str) -> str:
    return f"Siz kiritgan matn: {matn}" 
print(string_bilan_qaytairish("Salom"))

def nested_funksiya_sonning_boluvchilari(son: int) -> list:
    def boluvchilar(son1: int) -> list:
        natija = []
        for i in range(1, son1 + 1):
            if son1 % i == 0:
                natija.append(i)
        return natija
    return boluvchilar(son)
print(nested_funksiya_sonning_boluvchilari(12))

def eng_qimmat_mahsulot(**kwargs) -> str:
    eng_qimmat = max(kwargs, key=kwargs.get)
    return f"Eng qimmat mahsulot: {eng_qimmat}, Narxi: {kwargs[eng_qimmat]} so'm"
print(eng_qimmat_mahsulot(olma=5000, banan=7000, uzum=6000, anor=8000))

def palindrom(*args) -> list:
    natija = []
    for matn in args:
        if matn == matn[::-1]:
            natija.append(matn)
    return natija
print(palindrom("level", "dunyo", "radar", "python", "madam"))

def katta_harf(matn: str)->str:
    return matn.capitalize()
print(katta_harf("salom dunyo"))

def guruhga_ajratish_musbat_manfiy_nol(*args)-> tuple:
    musbat=[]
    manfiy=[]
    nol=[]
    for son in args:
        if son > 0:
            musbat.append(son)
        elif son < 0:
            manfiy.append(son)
        else:
            nol.append(son)
            print((musbat, manfiy, nol))
    return (musbat, manfiy, nol)
print(guruhga_ajratish_musbat_manfiy_nol(5, -3, 0, 7, -1, 0, 4, -6))

def chastota(matn: str)-> dict:
    natija={}
    for harf in matn:
        if harf in natija:
            natija[harf] += 1
        else:
            natija[harf] = 1
    return natija
print(chastota("salom dunyo"))

def alfabet_tartibi(*args)-> list:
    return sorted(args)
print(alfabet_tartibi("banana", "apple", "orange", "grape"))

def sonlar_kvadirati(*args)-> list:
    kvadratlar=[]
    for son in args:
        kvadratlar.append(son ** 2)
    return kvadratlar
print(sonlar_kvadirati(1,2,3,4,5))

def rekursiv_ichki_funksiya_faktoryal(son: int) -> int:
    def faktoryal(n: int) -> int:
        if n == 0 or n == 1:
            return 1
        else:
            return n * faktoryal(n - 1)
    return faktoryal(son)
print(rekursiv_ichki_funksiya_faktoryal(5))





