shipping = 10

def calculate_total(cart):
    print(cart + shipping)

calculate_total(94)

#-------------------------------

single_player = True

if single_player:
    player_1 = "Mario"

print(f"Player 1: {player_1}")
#-------------------------------
rent = 1000

def calculate_spendings(gros):
    print(f"Total: {rent + gros}")

print(f"Rent: {rent}")
calculate_spendings(300)

#---------------------------
price = 100
discount = 10

for i in range(2):
    price = price - discount

print(f"Discount: {discount}")
print(f"Price: {price}")
#--------------------------------
def add_shipping(cart):
    if cart < 100:
        print(f"Total: {cart + 10}")
    else:
        print(f"Total: {cart}")
add_shipping(45)
add_shipping(200)
