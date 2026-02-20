from tkinter import*

root=Tk()
root.title("length converter")
root.geometry("300x400")

def convert():
    inches=float(entry_box.get())
    centimeters=inches*2.54
    lbl2.config(text=centimeters)

lbl=Label(root,text='enter the length to convert it to inches',bg="pink",fg="white")
entry_box=Entry(root)
lbl2=Label(root,text="",bg="pink",fg="black")
btn=Button(root,text="calculate",bg="pink",fg="white",command=convert)

lbl.pack()
entry_box.pack()
lbl2.pack()
btn.pack()

root.mainloop()