import turtle

# create turtle object
t = turtle.Turtle()

# set pensize and color
t.pensize(2)
t.pencolor("blue")

# drw a star patern
def draw_star(size):
    for _ in range(5):
        t.forward(size)
        t.right(144)

for i in range(5, 60, 10):
    draw_star(i)
    t.penup()
    t.goto(t.xcor() + 20, t.ycor() - 20)
    t.pendown()

turtle.done()