from time import *
import random as rd

def mistake(par_test,user_test):
    error=0
    for i in range(len(par_test)):
        try:
            if par_test[i] != user_test[i]:
                error+=1
        except :
            error+=1
    return error


def speed_time(time_s,time_e,user_input):
    time_dealy=time_e - time_s
    time_R=round(time_dealy,2)
    speed = len(user_input)/time_R
    return round(speed)

test=["The rapid pace of technological innovation in 2025 continues to redefine how we interact with digital interfaces and automated systems.","Success in this era demands a blend of technical proficiency and the ability to maintain focus amidst a constant stream of information.","As you type these words, notice the rhythm of your keystrokes and the precision of your movements, for mastering the keyboard remains a fundamental skill in our increasingly connected world.","Bye all the best now we calculate your typing speed and also your errors.","Be patient and always clam don't panic So you easaly Win's every game."]

test1=rd.choice(test)
print("***** Typing Speed *****")
print(test1)
print()
print()
time_1=time()
test_input=input("Enter: ")
time_2=time()

print("Speed: ", speed_time(time_1,time_2,test_input), " w/sec")
print("Error: ", mistake(test1,test_input))