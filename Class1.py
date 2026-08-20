import turtle

# create turtle object
t = turtle.Turtle()

# set pensize and color
t.pensize(2)
t.pencolor("blue")

# drw a wsquarwe using for loop
for _ in range(4):
    t.forward(100)
    t.right(90)

turtle.done()