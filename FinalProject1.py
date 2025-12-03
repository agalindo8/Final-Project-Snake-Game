#Snake Game 
#By Angel Galindo inspired by @TokyoEdTech

import turtle
import time
import random

delay = 0.1

#Screen
window = turtle.Screen()
window.title("Snake Game")
window.bgcolor("blue")
window.setup(width=600, height=600)
window.tracer(0) #Turns off screen

# Snake head
head = turtle.Turtle() 
head.speed(0) #animation speed for the snake
head.shape("circle")
head.color("purple")
head.penup() #turle module is designed to draw lines, we inserted "penup" so it wont draw a line
head.goto(0,0) #this will set the snake in the middle of the screen
head.direction = "stop"

#Snake food
food = turtle.Turtle() 
food.speed(0) 
food.shape("square")
food.color("red")
food.penup() 
food.goto(0,100) 
food.direction = "stop"

#Functions

def go_up():
    head.direction = "up"
def go_down():
    head.direction = "down"
def go_left():
    head.direction = "left"
def go_right():
    head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y+20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y-20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x-20)
    if head.direction == "right":
        x = head.xcor()
        head.setx(x+20)

#Keyboard bindings (combines key press with a function)
window.listen()
window.onkeypress(go_up, "w")
window.onkeypress(go_down, "s")
window.onkeypress(go_left, "a")
window.onkeypress(go_right, "d")

#game loop
while True:
    window.update() #Everytime it goes through the loop it update the screen, which will allow us to see the snake

#this function is going to place the food at a random spot when the snake touches it
    if head.distance(food) < 20:
        x = random.randint(-290,290) # since the dimension are 600x600 we put those coordinates so that the food wont go out of the screen
        y = random.randint(-290,290)
        food.goto(x,y)


    move() 

    time.sleep(delay) #slows down the snake

window.mainloop()