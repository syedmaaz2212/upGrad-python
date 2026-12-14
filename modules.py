import math
import datetime
import os
import random

#--------------------------------- import math eg. -------------------------------------#
# r = float(input("Enter radius of the circle: "))
# area = math.pi * (r ** 2)
# areaRup = math.ceil(area)
# areaRdown = math.floor(area)
# print(f"Area of the circle : {area}")
# print(f"Area of the circle (Round up) : {areaRup}")
# print(f"Area of the circle (Round down) : {areaRdown}")

#------------------------------- import datetime eg. -----------------------------------#
# now = datetime.datetime.now()
# print(f"Today is {now.day} of the month {now.month} in the year {now.year}")
# year_remaining = 2050 - now.year
# print(f"There are {year_remaining} years remaining to reach the year 2050.")

#---------------------------------- import os eg. --------------------------------------#
# print(os.getcwd())

# total_py_files = 0

# for i in os.listdir():
#     if i.endswith(".py"):
#         print(i)
#         total_py_files += 1

# print(f"Total .py files in the directory are : {total_py_files}")

#-------------------------------- import random eg. ------------------------------------#
# letters = ""

# for i in range(8):
#     ascii = random.randint(65, 90)
#     letters += chr(ascii)

# print(f"Random generated letters : {letters}")

#---------------------- Persistent Run Counter (os + File I/O) -------------------------#
# if not (os.path.exists("counter.txt")):
#     file = open("counter.txt", "w")
#     file.write("1")
#     file.close()
# else:
#     with open("counter.txt", "r") as file:
#         count = int(file.read())

#     count += 1

#     with open("counter.txt", "w") as file:
#         file.write(str(count))

#     print(f"This script has been run {count} times.")

#-------------------- Activity Logger (datetime + File Append "a") ---------------------#
# task = input("Enter your task: ")
# now = datetime.datetime.now()

# with open("activity_log.txt", "a") as file:
#     file.write(f"{now.strftime('%Y-%m-%d %H:%M:%S')} - {task}\n")

# with open("activity_log.txt", "r") as file:
#     print(file.read())

#------------------------ Factorial Quiz Game (math + random) --------------------------#
# n = random.randint(3, 7)
# a = int(input("Guess the Factorial of random number (3-7): "))

# if math.factorial(n) == a:
#     print(f" You guessed correct the number was {n}")
# else:
#     print(f" Unfortunately, the number guessed was wrong.\n Number : {n} \n It's Factorial : {math.factorial(n)}")

#--------------- Random Secret Code File (random + chr + os + File I/O) ----------------#
secret = ""

for i in range(6):
    secret += chr(random.randint(65, 90))

if not (os.path.exists("secret.txt")):
    with open("secret.txt", "w") as file:
        file.write(secret)
else:
    with open("secret.txt", "r") as file:
        print(f"Secret is : {file.read()}")