import turtle

# create turtle object
t = turtle.Turtle()

# set pensize and color
t.pensize(2)
t.pencolor("blue")

# drw a wsquarwe using for loop
def draw_polygon(sides, lenth):
    angle = 360 / sides
    for _ in range(sides):
        t.forward(lenth)
        t.right(angle)

# draw a polygonal 6 sides
draw_polygon(6,70)

turtle.done()