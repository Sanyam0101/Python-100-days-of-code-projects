from tkinter import *

window = Tk()
window.title("my first GUI program")
window.minsize(width=500,height=300)

my_label = Label(text='i am a label' , font=('arial', 24, "bold"))
my_label.pack()

my_label["text"] = "new text"
my_label.config(text="new text")
my_label.place(x=100,y=200)

def button_clicked():
    print("i got clicked")
    new_text = input.get()
    my_label.config(text= new_text)

button = Button(text= "click me", command=button_clicked)
button.pack()


input = Entry(width=10)
input.pack()
print(input.get())






window.mainloop()
