def add_sports(plans):
    plans[0] = "jogging"

plans = [ "reading", "brunch with meg", "cooking", "netflix" ]
add_sports(plans)
print(plans)

def is_valid(parts):
    print(len(parts) == 2)

email = "lourier@gmail.com"
user_and_domain = email.split("@")

is_valid(user_and_domain)


def onboard_passengers(bookings):
    counter = 0
    while counter <= bookings:
        counter +=1
    print("Onboarding passengers")

onboard_passengers(4)

def help(customers):
    counter = 1
    while counter < customers:
        print(f"Customer no. {counter} go to the next free desk")

        counter += 1

help(3)
