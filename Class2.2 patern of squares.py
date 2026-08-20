import turtle

# create turtle object
t = turtle.Turtle()

# set pensize and color
t.pensize(2)
t.pencolor("blue")

# drw a nested squares
for i in range(36):
    for _ in range(4):
        t.forward(100)
        t.right(90)
    t.right(10)
    

turtle.done()