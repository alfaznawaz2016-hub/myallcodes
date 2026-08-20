#day 23
# target 100 code writing
def calculate(operator,x,y):            #1
    if operator == "+":                 #2
        print(x + y)                    #3
    else:
        print(f"unknown: {operator}")   #4
calculate("+",30,10)                    #5



def calculate(operator,x,y):            #6
    if operator == "+":                 #7
        print(x + y)                    #8
    elif operator == "-":               #9
        print(x - y)                    #10
    else:                               #11
        print(f"unknown: {operator}")   #12
calculate("-",30,10)                    #13



def status(inbox):                      #14
    if inbox > 1000:                    #15
        print("Inbox full")             #16
    print("You have new messagges")     #17
status(900)                             #18



def show_notification(score):           #19
    if score < 30:                      #20
        print("Score too low")          #21
    else:                               #22
        print("On to the next level!")  #23
show_notification(40)                   #24


def show_score(score):                  #25
    if score < 30:                      #26
        print("Score too low")          #27
    elif score == 100:                  #28
        print("Top score")              #29
    else:                               #30
        print("On the next level")      #31
show_score(100)                         #32



def onboard_passengers(bookings):       #33
    counter = 1                         #34
    while counter <= bookings:          #35
        print(f"Passenger {counter} on board") #36
        counter += 1                    #37
onboard_passengers(4)                   # 38
