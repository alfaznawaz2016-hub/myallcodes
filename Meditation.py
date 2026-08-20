class meditate:
    def __init__(self,time,day):
        if time <= 10 and day <= 10:
            print("Basic \n"
                  "-------")
        elif time >= 25 and day <= 25:
            print("Advance\n"
                  "---------")
        elif time >= 60 and day <= 33:
            print("God\n"
                  "-----")
        elif time<= 10 and  day > 55:
            print("Absolute GOD \n"
                  "-------------")


meditate(4,54)
meditate(5,215)     # 08 octt


meditate(3, 216)   # 11 Oct
