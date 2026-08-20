import turtle

# create turtle object
t = turtle.Turtle()

# function to draw a polygon
def draw_polygon(sides, lenth):
    angle = 360/ sides
    for i in range(sides):
        t.forward(lenth)
        t.right(angle)


draw_polygon(8,100)

turtle.done()