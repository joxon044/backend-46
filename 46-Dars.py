# 1 masala
def darajaga_oshir():
    a = float(input("a sonini kiriting: "))
    b = float(input("b sonini kiriting (daraja): "))
    natija = a**b
    return natija
natija = darajaga_oshir()
print(f"Natija: {natija}")


# 2 masala
def baho():
    ball = float(input("Balingizni kiriting: "))
    if 90 <= ball <= 100:
        print("A")
    elif 70 <= ball <= 89:
        print("B")
    elif 50 <= ball <= 69:
        print("C")
    elif 0 <= ball <= 49:
        print("Yiqildi")
baho()


# 3 masala
def true_false():
    son = float(input("Ixtiyoriy kiriting: "))
    if son % 2 == 0:
        print(True)
    else:
        print(False)
true_false()



# 4 masala
def x2_x3():
    i_son = float(input("Ixtiyoriy kiriting: "))
    print(f"Siz kiritgan sonning 2 baravari {i_son*2}")
    print(f"Siz kiritgan sonning 3 baravari {i_son*3}")
x2_x3()



# 5 masala
def ism_yosh():
    ism = input("Ismingizni kiriting: ")
    yosh = input("Yoshingizni kiriting: ")
    print(f"Salom {ism}, siz {yosh} yoshdasiz")
ism_yosh()