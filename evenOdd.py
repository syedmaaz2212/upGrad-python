import pyttsx3
engine = pyttsx3.init()

num = int(input("Enter a number: "))

if (num % 2 == 0):
    print(f"{num} is an Even number.")
    engine.say(f"{num} is an Even number.")
    engine.runAndWait()
else:
    print(f"{num} is an Odd number.")
    engine.say(f"{num} is an Odd number.")
    engine.runAndWait()
