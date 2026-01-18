import tkinter

window = tkinter.Tk()
window.title("Mile to Km Converter")
window.minsize(width=300, height=100)

my_label = tkinter.Label(text="Miles", font = ("Arial", 10, "bold"))
my_label.pack(side = "left")



window.mainloop()