#coding python
#day24

def onboard_riding(bookings):                           #1
    counter = 1                                         #2
    while counter <= bookings:                          #3
        print(f"Passenger {counter}")                   #4
        counter +=1                                     #5

onboard_riding(10)                                      #6



def display_programs(total_files):                      #7
    for i in range(total_files):            
        print(f"Downloading file {i} out of total files")#8

display_programs(3)                                     #9


def do_countation(counter):                             #10
    while counter >0:                                   #11
        print(counter)                                  #12
        counter -=1                                     #13
    print("Go")                                         #14

do_countation(3)                                        #15


def display_status(rows):                               #16
    counter = 0                                         #17
    while counter < rows:                               #18
        print("***")                                    #19
        counter += 1                                    #20

display_status(2)                                       #21



def show_progress(total):                               #22
    for i in range(total):                                #23
        print(f"Installing next update")                #24

show_progress(3)                                        #25



def show_progress(total):                               #26
    for i in range(total):                              #27
        print(f"I Love You")                #28

show_progress(10)                                        #29




def files(total_files):                                 #30
    for i in range(total_files):                        #31
        print(f"Downloading file {i} out of {total_files}")#32

files(4)                                                #33

