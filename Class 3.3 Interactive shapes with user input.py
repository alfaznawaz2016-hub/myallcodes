import turtle

# create turtle object
t = turtle.Turtle()

def draw_spiral(turn_angle,step_increment, max_steps):
    for i in range(max_steps):
        t.forward(i * step_increment)
        t.right(turn_angle)

turn_angle= int(input("Turn angle:      "))
step_increment = int(input("Step increment:     "))
max_steps = int(input("Number of steps:     "))

draw_spiral(turn_angle, step_increment,max_steps)
turtle.done()