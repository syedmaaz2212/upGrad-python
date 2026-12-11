#---------------------------------- Class Teacher --------------------------------------#
# initiating class

# class Teacher:
#   def __init__(self, name, subject, salary):
#     self.name = name
#     self.subject = subject
#     self.salary = salary

#   def display(self):
#     print(f" Teacher name : {self.name} \n Subject Teaches : {self.subject} \n Salary : {self.salary}")  

#initiating object

# t = Teacher("Loid", "Psychology", "1,50,000")
# t.display()

#-------------------------------- Class Car Showroom ------------------------------------#
class Cars:
    def __init__(self, brand, modal, price, carsSold, remainingStock):
        self.brand = brand
        self.modal = modal
        self.price = price
        self.sold = carsSold
        self.stock = remainingStock

    def inventory(self):
        print(f" Brand : {self.brand} \n Modal : {self.modal} \n Price : {self.price} \n Cars Sold : {self.sold} \n Stock Remaining : {self.stock}")

    def add_car(self, addedCars):
        self.stock += addedCars
        print(f"Added {addedCars} more units in the showroom.")

    def sell_car(self, sell):
        self.sold += sell
        self.stock -= sell
        print(f"Cars sold : {self.sold}, Stock remaining : {self.stock}")

BMW = Cars("BMW", "M4", "$300,000", 7, 3)
BMW.add_car(10)
BMW.sell_car(2)
BMW.inventory()

#---------------------------------- Class Student --------------------------------------#
# class Student:
#   def __init__(self, name, age, stream, address, contact):
#     self.name = name
#     self.age = age
#     self.stream = stream
#     self.address = address
#     self.contact = contact

#   def display(self):
#     print(f" Student name : {self.name} \n Stream : {self.stream} \n Age : {self.age} \n Address : {self.address} \n Contact : {self.contact}")  

# student1 = Student("Brock", 21, "Science", "London", "(999)-293-392")
# student1.display()

#---------------------------------- Class Sports ---------------------------------------#
# class Sports:
#   def __init__(self, name, players, isPlayedIn, isOlympicGame):
#     self.name = name
#     self.players = players
#     self.isPlayedIn = isPlayedIn
#     self.isOlympicGame = isOlympicGame

#   def display(self):
#     print(f"\n Sport name : {self.name} \n Players needed : {self.players} \n Is played : {self.isPlayedIn} \n Is an Olampic Game : {self.isOlympicGame}")  

# sport1 = Sports("Hockey", 22, "Outdoor", "Yes")
# sport2 = Sports("Chess", 2, "Indoor", "No")
# sport1.display()
# sport2.display()