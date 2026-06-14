from tkinter import*
window=Tk()

window.title("game zone")
window.geometry("500x500")
l=Label(text="welcome to mini gaming zone", fg="light blue", bg="black",height=3,width=30,font=("algerian",20))
l.pack()
b=Button(text="click here to start", fg="green", bg="black",height=2,width=20,font=("algerian",20))
b.pack()
e=Entry(fg="pink", bg="light blue",width=20)
e.pack()
t=Text(fg="yellow", bg="white",height=5,width=20)
t.pack()

window.mainloop()