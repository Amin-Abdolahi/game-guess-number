import random
import time

print("you have 10 second time for ich answer")
print("Enter q to quite game")
input("press any key to start game: ")

# 1) choose random numbers and operator
def generate_initials():
    number_one = random.randint(1,9)
    number_two = random.randint(1, 9)
    operator = random.choice(["+", "-", "*"])
    return number_one, number_two, operator
# 2) ask question from user
def create_question(num1, num2, operand):
    if num1 > num2:
        big_num = num1
        small_num= num2
    else:
        big_num = num2
        small_num = num1
    if operand == "+":
        result = big_num + small_num
        print(f"{big_num} + {small_num} = ?")
    elif operand == "-":
        result = big_num - small_num
        print(f"{big_num} - {small_num} = ?")
    else:
        result = big_num * small_num
        print(f"{big_num} * {small_num} = ?")
    return  result
best_time = 999999
time_limit = 10
counter  =  0
score  =  0
while counter < 10:
    num_1, num_2, operand = generate_initials()
    result = create_question(num_1, num_2, operand )
    start_time = time.time()
# 3) get answer from user
    user_answer = input("your answer:  ")
    if user_answer.strip().lower() == "q":
        break
    end_time = time.time()
    time_spend = end_time - start_time
    if time_spend < best_time:
        best_time = time_spend
    # 4) check answer
    if  time_spend >  time_limit :
        counter += 1
        print("times up, your answer couldn't be submit.")
        continue
    try  :
        user_answer = int(user_answer)
        if result == user_answer :
            print("perfect!")
            score += 1
            counter += 1
        else:
            print("wrong!")
            counter += 1
    except  ValueError:
            print("just enter number")
            continue

print(f"your score : {score}, you tried {counter} times.")
print(f"Your best time: {best_time:.2f} seconds.")

# 4) check answer
# 5) give feedback
