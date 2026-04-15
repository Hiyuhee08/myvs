import turtle as tur
import colorsys as cs

tur.speed(0)
tur.bgcolor("black")
tur.width(2)

for i in range(180):
    tur.color(cs.hsv_to_rgb(abs(90-i)/90,abs(90-i)/90, 1))
    tur.forward(100)
    tur.right(90)
    tur.circle(50)
    tur.left(180)
    tur.forward(100)
    tur.left(2)



tur.done()
