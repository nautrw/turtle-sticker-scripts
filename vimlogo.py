# made with ♥️ in nvim!

from math import sqrt
from turtle import *


class NoChange:
    def __enter__(self, *_, **__):
        penup()
        return self

    def __exit__(self, *_, **__):
        pendown()
        return False


## SETUP
screen = Screen()
screen.setup(width=1600, height=1600)
screen.screensize(canvwidth=400, canvheight=400)
screen.setworldcoordinates(-200, -200, 200, 200)
pensize(5)  # pensize must be *5
speed(0)


def onclick(x, y):
    print(x, y)


getscreen().onclick(onclick)

## CONTINUE

side_length = 200
leg_length = side_length / sqrt(2)
diamond_border_width = 5

penup()
back(100)
pendown()

### DIAMOND
# chamfer of the diamond
diamond_border_width = 5
diamond_border_leg = side_length - (diamond_border_width * 2) / sqrt(2)
for chamfer_color in ["#66FE98", "#027D17", "#005D04", "#45FE02"]:
    pensize(1)

    begin_fill()
    left(45)
    forward(side_length)
    right(135)
    forward(diamond_border_width)
    right(45)
    forward(diamond_border_leg)
    right(45)
    forward(diamond_border_width)
    right(90)
    color(chamfer_color)
    end_fill()
    color("black")
    right(135)
    forward(side_length)
    left(135)

    pensize(5)


# top of the diamond
color("black")
begin_fill()

with NoChange():
    forward(diamond_border_width)
    left(45)

pensize(1)
for _ in range(4):
    forward(diamond_border_leg)
    right(90)

color("#019933")
end_fill()

with NoChange():
    seth(0)
    back(diamond_border_width)
    left(45)

color("black")
pensize(5)
for _ in range(4):
    forward(side_length)
    right(90)

# getscreen().getcanvas().postscript(file="a.eps")

with NoChange():
    # ok i give up
    goto(-57.22, -95)
    seth(0)
    pensize(10)

begin_fill()
forward(22.22)
left(45)
forward(side_length * 1.35)
left(45)
forward(15)
left(45)
forward(10)
left(45)
forward(75)
left(45)
forward(10)
left(45)
forward(15)
left(45)
forward(10)
left(45)
forward(10)
right(135)
forward(side_length * 0.75)
right(135)
# did a funni
forward(side_length * .53035)
right(90)
forward(15)
left(45)
forward(10)
left(45)
forward(15)
left(45)
forward(10)
left(45)
forward(75)
left(45)
forward(10)
left(45)
forward(15)
left(45)
forward(10)
left(45)
forward(15)
right(90)
forward(side_length * 0.86925)
left(45)
forward(14.14)
# color("#cccccc")
color("#FEFEFE")
end_fill()

color("black")
with NoChange():
    goto(-54.72, -95)
    seth(90)
    forward(10)
    seth(0)

begin_fill()
pensize(1)
forward(20)
goto(148.42, 98.42)
left(90)
forward(10)
left(45)
forward(5)
left(45)
forward(67.5)
left(45)
forward(5)
left(45)
forward(10)
left(45)
forward(4)
left(45)
forward(25)
goto(-30, -35)
goto(-30, 95)
forward(20)
left(45)
forward(5)
left(45)
forward(10)
left(45)
forward(5)
left(45)
forward(67.5)
left(45)
forward(5)
left(45)
forward(10)
left(45)
forward(5)
left(45)
forward(17.5)
print(pos())
goto(-60, -80)
right(45)
forward(7)
color("#CCCCCC")
end_fill()

hideturtle()
# getscreen().getcanvas().postscript(file="vimlogo.eps")
done()
