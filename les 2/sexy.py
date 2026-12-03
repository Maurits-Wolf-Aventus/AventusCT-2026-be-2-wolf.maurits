import math
import json
import turtle
getal = 9
wortel = math.sqrt(getal)
macht = math.pow(getal, 4)

print("wortel:", wortel)
print("4e macht:", macht)

persoon = {
    "naam": "MrDutchCat",
    "leeftijd": 19,
    "favoriete_kleur": "Paars"
}

json_string = json.dumps(persoon)
print(json_string)

python_data = json.loads(json_string)
print(python_data)
for i in range(4):
    turtle.forward(100)
    turtle.right(90)
turtle.penup()
turtle.goto(180, -40)
turtle.pendown()
turtle.circle(60)
turtle.penup()
turtle.goto(-160, -30)
turtle.pendown()
for i in range(5):
    turtle.forward(110)
    turtle.right(144)
turtle.done()
