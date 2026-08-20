#python universe
class car:
    wheels = 4
    doors = 4


    def start_engine(self):
        print("Vroom!")

my_car = car()
print(my_car.wheels)
my_car.start_engine()


import math
print("The vslue of pi is")
print(math.pi)

print("The square root of 16 is")
print(math.sqrt(16))


'''import pygal

pie = pygal.Pie()
pie.title = "Time spent on social media networks"

pie.add("X",47)
pie.add("Facebook",23)
pie.add("Instagram", 30)

pie.render_in_browser()'''

print("Rounded up to the nearest number")
rounded = math.ceil(22.7324)
print(rounded)



users = ["Alex", "Ben", "chelesa" ]

if "Diane" in users:
    print("User found")


animals = [ 'cat', 'dog', 'elephant']
print(len(animals))

scores = [22, 15, 67, 4 ]
average = sum(scores) / len(scores)
print(average)
    
desks = 6
users = 7
if users > desks:
    raise ValueError("Input data is not valid")
