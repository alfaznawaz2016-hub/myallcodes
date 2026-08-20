#python
 
try:
    login(user)
except:
    print("User not known, please try again")


hours = []
try:
    average = sum(hours) / len(hours)
except:
    average = 0

print(average)

details = {"neme" : "Helena",
           "occupation": "carpenter",
           "age" : 35 }
try:
    age = details["age"]
except:
    raise NameError("No age value in record")
else:
    print(f"Maximum heart value in record is {220 - age}")
total = 5
people = 10

try:
    share = total / people

except:
    pass
else:
    print("Your share is" + str(share) + "units")

entry = 50

try:
    result = entry*1.5
except:
    raise ValueError("Result cannot be calculated")
else:
    print(result)
finally:
    print("Try another value")
