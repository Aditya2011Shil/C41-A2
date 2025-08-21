import turtle
sc=turtle.Screen()
pen=turtle.Turtle()
pen.color("Red")
pen.pensize(10)
for i in range(5):
    pen.forward(200)
    pen.left(144)

pen.penup()
pen.goto(-150,100)
pen.pendown()

pen.color('aqua')
for i in range(3):
    pen.forward(100)
    pen.left(120)
pen.penup()
pen.goto(-150,150)
pen.pendown()

for i in range(3):
    pen.forward(100)
    pen.right(120)