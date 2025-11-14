# def strukturasi
from codecs import replace_errors


#
# def get_info(name,age,address,tel='98'):
#     answer=f"Ismi:{name} yoshi:{age} manzil:{address} nomer:{tel}"
#     print(answer)


# get_info('ali','yigirma','chorsu','99')
# get_info(tel='90',age=50,name='vali',address='kocha')
# get_info('sobir',40,'samarq')


# def aralash(x):
#     print(x)
# sonlar=[2,3,4,5,6]
# aralash([90,80])
# aralash(sonlar)


# def hisobla(x,y):
#     answer=x+y
#     name='Saidazim'
#     return answer,name
# print(name)
# print(hisobla(6,7)+30)
# print(hisobla(6,7)+9)
# javob=hisobla(80,40)
# print(javob)
# print(type(javob))
# print(20,'salom')
# print(type(hisobla(30,20)))


# def check_login(ps):
#     parol='eshshak'
#     if ps==parol:
#         return "kir iplos"
#     else:
#         return f"o'zing oshanaqa {ps}"
#
# # new=check_login('eshshak')
# # print(new)
#
# while True:
#     user=input("parolni yoz:")
#     if user=='no':
#         break
#     data=check_login(user)
#     print(data)
#     if data=="kir iplos":
#         break

# def hisob(salary,leviy,hunar,*args):
#     return salary,args


# hisob(90,50,40)
# hisob([90,50,40])

# new=hisob(10,'baloni bor',30000,2000,'chekish')
#
# print(new)


#
# def hisobla(salary,leviy,hunar,*args):
#     data=list(args)
#     data.extend([salary,leviy,hunar])
#     return data
# new=hisobla(10,'baloni bor',30000,2000,'chekish')
# print(new)










# x=20
# print(x)
# def cheking():
#     global x
#     x=10
#     return x
#
# print(x)
# print(cheking())
# print(x)

# def data_create(**x):  # dict
#     return x
#
# new=data_create(x='nima',name='ali',age=20,add='chorsu')
# print(new)

def luboyi(*args,**kwargs):
    kwargs['ha']=args
    args=list(args)
    args.append(kwargs)
    return args

new=luboyi(1,2,3,4,4,name='ali')
print(new)
