from turtle import *

def window_big_house5555(coordinates1):
    penup()
    goto(coordinates1)
    pendown()
    begin_fill()
    color("yellow")
    forward(30)
    right(90)
    forward(40)
    right(90)
    forward(30)
    right(90)
    forward(40)
    right(90)
    end_fill()

def doors_houses699(coordinates2):
    penup()
    goto(coordinates2)
    pendown()
    begin_fill()
    color("brown")
    forward(30)
    left(90)
    forward(45)
    left(90)
    forward(30)
    left(90)
    forward(45)
    left(90)
    end_fill()

def big_house4(coordinates3):
    penup()
    goto(coordinates3)
    pendown()
    begin_fill()
    color("black")
    forward(100)
    left(90)
    forward(160)
    left(90)
    forward(100)
    left(90)
    forward(160)
    left(90)
    end_fill()

def window_shop88(coordinates4):
    penup()
    goto(coordinates4)
    pendown()
    color("grey")
    begin_fill()
    color("light blue")
    forward(30)
    left(90)
    forward(40)
    left(90)
    forward(30)
    left(90)
    forward(40)
    left(90)
    end_fill()

def shop7(coordinates5):
    penup()
    goto(coordinates5)
    pendown()
    color("grey")
    begin_fill()
    color("red")
    forward(160)
    left(90)
    forward(100)
    left(90)
    forward(160)
    left(90)
    forward(100)
    left(90)
    end_fill()

def background_down1():
    penup()
    goto(-200,-200)
    pendown()
    color("grey")
    begin_fill()
    forward(400)
    left(90)
    forward(200)
    left(90)
    forward(400)
    left(90)
    forward(200)
    left(90)
    end_fill()

def background_up2():
    penup()
    goto(-200,0)
    pendown()
    color("blue")
    begin_fill()
    forward(400)
    left(90)
    forward(200)
    left(90)
    forward(400)
    left(90)
    forward(200)
    left(90)
    end_fill()

def moon3(coordinates6):
    penup()
    goto(coordinates6)
    pendown()
    begin_fill()
    color("light grey")
    circle(50)
    end_fill()

speed(10)


background_down1()

background_up2()

coordinates6 = 145,95
moon3(coordinates6)

coordinates3 = -190,-35
big_house4(coordinates3)

coordinates1 = -180,115
window_big_house5555(coordinates1)
coordinates1 = -140,115
window_big_house5555(coordinates1)
coordinates1 = -180,65
window_big_house5555(coordinates1)
coordinates1 = -140,65
window_big_house5555(coordinates1)

coordinates2 = -150,-30
doors_houses699(coordinates2)

coordinates5 = 20, 0
shop7(coordinates5)

coordinates4 = 30, 55 
window_shop88(coordinates4)
coordinates4 = 140, 55
window_shop88(coordinates4)

coordinates2 = 68, 3
doors_houses699(coordinates2)

coordinates2 = 102, 3
doors_houses699(coordinates2)

hideturtle()
exitonclick()
