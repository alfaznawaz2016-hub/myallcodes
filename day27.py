import statistics, math

diameters = [ 9,7,4,6 ]
result = statistics.mean(diameters)
print(f"Mean diameter {result} ")

print("Value of pi is: ")
print(math.pi)

from math import pi

print("Value of pi is:" )
print(pi)

#--------------------------
from statistics import mean
test_scores = [ 33, 7, 4, 6 ]
result = mean(test_scores)
print(f"Mean result is {result} ")

#--------------------------

active_time = [2,2,4,5]
result = statistics.mean(active_time)

print(f"Mean is {result}")

#------------------
from matplotlib import pyplot

x= [0,1]
y=[0,1]

pyplot.plot(x,y)
pyplot.show()
