#code for Stat PA asg
import numpy as np
import turtle as tur
import random as rand


def random_walk(steps, step_size, drunks):
    directions = list(range(360))

    # directions = [0, 90, 180, 270] 

    # directions = [0, 60, 120, 180, 240, 300]

    # directions = [45, 135, 225, 315]

    # directions = [0, 45, 90, 135, 180, 225, 270, 315]

    drunk_colors = ["red", "yellow", "green"]
    displacement = 0

    for i in range(steps):
        for t in drunks:
            t.pencolor(rand.choice(drunk_colors))
            t.setheading(rand.choice(directions))
            t.forward(step_size)
            t.dot(5,t.pencolor())#shows nodes (each turning point)

    for t in drunks:
        final_x, final_y = t.position()
        t.dot(20,"white") #final position marker for zoom effect
        final_line.penup()
        final_line.goto(0,0)
        final_line.pendown()
        final_line.goto(final_x, final_y)
        final_line.dot(5) #final position marker

    displacement = np.sqrt((final_x * final_x + final_y * final_y))
    for t in drunks:
        t.clear()
        t.hideturtle()
    return displacement

# Create screen
screen = tur.Screen() 
final_line = tur.Turtle()
final_line.pencolor("white")


#parameters
drunk_men = 1
steps = 1000 # no of steps the drunk man takes in each simulation
perStepDistance = 20

range_limit = 1000 # no of simulations

SumDisplacement = 0

for _ in range(range_limit):  # Repeat the walk according to range_limit times
    screen.bgcolor("black")

    drunks = []
    for _ in range(drunk_men):
        t = tur.Turtle()
        t.speed(0)
        t.penup()
        t.goto(0, 0)
        t.pendown()
        drunks.append(t)

    SumDisplacement += random_walk(steps, perStepDistance, drunks)
    print(f"Cumulative Displacement after simulation: {SumDisplacement}")
print(f"Average Displacement: {SumDisplacement / range_limit}")

tur.done()
