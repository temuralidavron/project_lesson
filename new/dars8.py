# def

# ism='ali'
# name='vali'
# javob=f"Assalomu alekum {ism}"
# answer=f"Assalomu alekum {name}"
# print(javob)
# print(answer)

# def salom_ber(name,age):
#     print(f"Assalomu alekum ismingiz:{name} yoshingiz:{age} yosh ekansiz")
#
# # salom_ber(33,'alijon')
# # salom_ber('vali',22)
# name=input('ismingiz')
# age=int(input("yoshingiz:"))
# salom_ber(name,age)



#
# def hisobla(x,y):
#     if x>y:
#         print(x)
#     elif y>x:
#         print(y)
#     else:
#         print("teng")
#
# while True:
#     user1=int(input("1-son yoz:"))
#     if user1 == 0:
#         break
#     user2=int(input("2-son yoz:"))
#
#     hisobla(user1,user2)





product=['olma','anor','behi']
# data={}
# while product:
#     tovar=product.pop()
#     narx=int(input(f"{tovar}-ning narxi:"))
#     data[tovar]=narx
# print(data)


# def narxlash(product):
#     data = {}
#     while product:
#         tovar = product.pop()
#         narx = int(input(f"{tovar}-ning narxi:"))
#         data[tovar] = narx
#     print(data)
# product=['olma','anor','behi']
# cars=['o','g','n','s']
# student=['abror','ibrohim','saidazim']
# narxlash(product)
# narxlash(cars)
# narxlash(student)
# narxlash('olma','behi','nok')


# def aralash(*args):  # *args arguments tuple
#     print(args)

# aralash(3,3,4,54,5,56,6,7)
# aralash(9)

# ism=' ali'
# print(nima+ism)



# def aralash(ism,hunar,adres='chilonzor'):
#     print(f"{ism} manzili {adres} {hunar}")
#
#
# aralash('ali','chakish',)
# aralash('vali','qoraqamish')
# aralash('kimdir','qayerdur')


from typing import TypedDict, Dict

LOGIN = "xon"
PASSWORD = "salom"


class ProductType(TypedDict):
    amount: int
    price: int
    sort: str


products: Dict[str, ProductType] = {
    'apple': {'amount': 123, 'price': 15_000, 'sort': 'Besh yulduz'},
    'rice': {'amount': 100, 'price': 30_000, 'sort': 'Xorazm lazer'},
    'potato': {'amount': 50, 'price': 6_000, 'sort': 'Qizil'},
}
bought_products = []

user_type: str = 'user'

print("Assalomu alaykum. Do'konimizga hush kelibsiz!")

COMMANDS = {
    "exit": "Chiqish buyrug'i",
    "buy": "Sotib olish",
    "admin": "Admin sifatida ishlash",
    "add": "Mahsulot qo'shish",
    "delete": "Mahsulotni o'chirish",
    "change": "O'zgartirish narxni o‘zgartirish",
    "commands": "Buyruqlar ro'yhati",
    "products": "Mahsulotlar ro'yhati",
    'bought_products': 'sotib olingan mahsulotlarni ekranga chiqaradi'

}

print(f"Tizim buyruqlari: \n{COMMANDS}\n")

while True:
    command = input("Buyruqni kiriting >>> ").lower()
    if command== 'bought products' or command=='my products':
        print(f"\n  Sotib olingan mahsulotlar:\n{bought_products}\nHaridingiz uchun rahmat!")

    if command == 'admin':
        login = input('Loginingizni kiriting >> ')
        parol = input('Parolingizni kiriting >> ')
        if login == LOGIN and parol == PASSWORD:
            user_type = "admin"
            print(" Admin sifatida tizimga kirdingiz.")
        else:
            print(" Login yoki parol xato.")

    elif command in {"exit", "quit", "close", "!q"}:
        break
    elif command == "buy":
        product_key = input("Mahsulot nomi >>> ")
        product = products.get(product_key)
        if product:
            amount = product['amount']
            if amount:
                how_much = input(f"Mahsulotimizdan {amount} dona bor. Narxi {product['price']}. Qancha olasiz >>> ")
                while not how_much.isdigit() or int(how_much) > amount:
                    how_much = input(f"{amount} dan kichik son kiriting >>> ")

                bought_products.append({
                    "product": product_key,
                    "how_much": how_much,
                    "price": int(how_much) * product["price"],
                })
                print(" Savatga qo‘shildi!")
            else:
                print("Ushbu mahsulot tugab qolgan.")
        else:
            print("Bunday mahsulot topilmadi.")

    elif command == "products":
        print(products)

    elif command == "add" and user_type == "admin":
        p_name = input("Mahsulot nomi: ")
        if p_name in products:
            print("Ushbu mahsulot avvaldan mavjud.")
            continue
        products[p_name] = {
            "price": int(input("Narxi: ")),
            "amount": int(input("Miqdori: ")),
            "sort": input("Navi: ")
        }
        print(" Muvaffaqiyatli qo‘shildi.\n")

    elif command == "change" and user_type == "admin":
        n_mahsulot = input('Narxini o‘zgartirmoqchi bo‘lgan mahsulot nomi >> ')
        if n_mahsulot in products:
            new_price = int(input('Yangi narxni kiriting >> '))
            products[n_mahsulot]['price'] = new_price
            print("Narx muvaffaqiyatli o‘zgartirildi!")
        else:
            print("Bizda bunday mahsulot yo‘q.")
            continue

    else:
        print("Bunday buyruq mavjud emas yoki sizda ruxsat yo‘q.")


