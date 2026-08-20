import turtle

# create turtle object
t = turtle.Turtle()

# set pensize and color
t.pensize(2)
t.pencolor("purple")

# drw a spiral
for i in range(50):
    t.forward(5 + i * 2)
    t.right(30)

turtle.done()