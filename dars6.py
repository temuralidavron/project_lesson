
# import random
#
#
# tomon=['left','center','right']
# goal=0
# negoal=0
# while True:
#     varatar=random.choice(tomon)
#     user_answer=input(f"{tomon} no:")
#     if user_answer=='no':
#         break
#     print(f"Siz tepdingiz {user_answer} tomonga")
#     print(f"Varata {varatar} tomonga sakaradi")
#     if not user_answer in tomon:
#         print(f"Faqat {tomon} tomonlarga tepish mumkin ")
#         continue
#     if user_answer==varatar:
#         negoal+=1
#         print("Negoool")
#     else:
#         goal+=1
#         print("Goal")
#     hisob=f"REAL{goal}:{negoal} BARCA"
#     print(hisob)
#     if goal==3:
#         print("Real yutdi")
#     if negoal==3:
#         print("Barsa yutdi")
#
#
#
# vektarina
# import random
#
# while True:
#     son1=random.randint(1,10)
#     son2=random.randint(1,10)
#     amal=random.choice(['*','/','+','-'])
#     if amal=='*':
#         javob=son1*son2
#     elif amal=='-':
#         javob=son1-son2
#     elif amal=='/':
#         javob=son1/son2
#     elif amal=='+':
#         javob=son1+son2
#     print(f"{son1}{amal}{son2}=?")
#     user_answer=input("Javobini yozing:")
#     if user_answer=='no':
#         break
#     if not user_answer.isdigit():
#         print("Javobni sonda yozing")
#         continue
#     if javob==int(user_answer):
#         print(f"Siz topdingiz {user_answer} kampyuter javobi {javob}")
#     else:
#         print("Topolmadingiz")
# 7 ta urinishdan keyin
#
#
# cars=['onix','nexia','tico','cobaltertyuijkol']
# new=[]
# for c in cars:
#     new.append(len(c))
# print(new)
#
# mashina_i=[]
#
# for car in cars:
#     if 'i' in car:
#         mashina_i.append(car)
# print(mashina_i)
# n=[4,5,4,6]
# answer=[len(a) for a in cars]
# print(answer)













