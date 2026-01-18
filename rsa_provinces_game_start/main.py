import turtle
import pandas

screen = turtle.Screen()
screen.title("RSA Provinces Game")
image = "rsa.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("rsa_provinces.csv")
all_provinces = data.province.to_list()
guessed_provinces = []

while len(guessed_provinces) < 9:
    province = screen.textinput(title=f"{len(guessed_provinces)}/9 Provinces Correct", prompt="What's another province's name?").upper()

    if province == "EXIT":
        missing_provinces = [province for province in all_provinces if province not in guessed_provinces]
        missing_provinces_df = pandas.DataFrame(missing_provinces)
        missing_provinces_df.to_csv("provinces_to_learn.csv")
        break

    if province in all_provinces:
        guessed_provinces.append(province)
        t =  turtle.Turtle()
        t.hideturtle()
        t.penup()
        province_data = data[data.province == province]
        t.goto(province_data.x.item(), province_data.y.item())
        t.write(province_data.province.item())

turtle.mainloop()
#screen.exitonclick()
