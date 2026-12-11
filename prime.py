import pyttsx3
engine = pyttsx3.init()

num = int(input("Enter a number: "))
count = 0

for i in range(1, num+1):
    if(num % i == 0):
        count += 1

if(count == 2):
    print(f"{num} is a prime number")
    engine.say(f"Yes, {num} is a prime number")
    engine.runAndWait()
else:
    print(f"{num} is not a prime number")
    engine.say(f"{num} is not a prime number")
    engine.runAndWait()