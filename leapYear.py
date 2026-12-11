import pyttsx3
engine = pyttsx3.init()

year = int(input("Enter a Year: "))

if(year % 4 == 0):
    print(f"{year} is a leap year")
    engine.say(f"{year} is a leap year")
    engine.runAndWait()
else:
    print(f"{year} isn't a leap year")
    engine.say(f"{year} isn't a leap year")
    engine.runAndWait()