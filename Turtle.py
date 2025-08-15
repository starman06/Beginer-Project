import turtle #imports the turtle module
import time # imports the time module

t = turtle.Turtle() # Create a turtle object

t.shape("turtle") #makes it a turtle
t.color("#00FF00") #makes it a green turtle

for x in range(4): # Loop to create a square
    time.sleep(1)
    t.forward(100)
    time.sleep(1)
    t.right(90)

turtle.done() #loops program until closed
