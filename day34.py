#python
try:
    value = 5 + 5
except:
    raise ValueError
else:
    print(value)

'''count = '7'
try:
    10/ count
except:
    raise ValueError('Count is not valid')'''
users = []

try:
    allocation = 100/len(users)
except:
    raise ValueError("No users found")
