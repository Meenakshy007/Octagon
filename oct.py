import turtle as t
t.bgcolor("red")
t.pensize(3)
t.pencolor("Yellow")
t.fillcolor("Green")
t.begin_fill()
t.speed(1)
for _ in range(8):
    t.forward(100)
    t.left(45)
t.end_fill()
t.done()
