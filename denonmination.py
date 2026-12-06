from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
window=Tk()
window.title("Denomination Caclulator")
window.geometry('650x400')
upload= Image.open('money.jpg')
uploaded= upload.resize((300,300))
image1= ImageTk.PhotoImage(uploaded)


label=Label(window,image=image1,bg='#85BB65')
label.place(x=180,y=20)


label2=Label(window,text='Welcome to the worlds best denonmination calculator !')
label2.place(x=180,y=340)

def msg() :
    x=messagebox.showinfo("Usage","Do you want to calculate your notes ? ")
    if x=='ok':
        calculator()
    else:
        exit()

button=Button(window,bg='#85BB65',fg='#3EB489',command=msg,text='Let use the worlds best money calculator')
button.place(x=260,y=360)

def calculator():
    top=Toplevel()
    top.configure(bg='#D0F0C0')
    top.geometry('650x450')
    top.title("Calculator")
    label3=Label(top,text='Enter the amount you wish')
    entry=Entry(top)

    label4=Label(top,text='$100')
    label5=Label(top,text='$50')
    label6=Label(top,text='$20')
    label7=Label(top,text='$10')
    label8=Label(top,text='$5')
    label9=Label(top,text='$2')
    label10=Label(top,text='$1')


   
    entry4=Entry(top)
    entry5=Entry(top)
    entry6=Entry(top)
    entry7=Entry(top)
    entry8=Entry(top)
    entry9=Entry(top)
    entry10=Entry(top)


    def calculate() :
        global amount
        amount=int(entry.get())
        n100=amount//100
        amount%=100
        n50=amount//50
        amount%=50
        n20=amount//20
        amount%=20
        n10=amount//10
        amount%=10
        n5=amount//5
        amount%=5
        n2=amount//2
        amount%=2
        n1=amount//1
        amount%=1



        entry4.delete(0,END)
        entry5.delete(0,END)
        entry6.delete(0,END)
        entry7.delete(0,END)
        entry8.delete(0,END)
        entry9.delete(0,END)
        entry10.delete(0,END)



        entry4.insert(END,str(n100))
        entry5.insert(END,str(n50))
        entry6.insert(END,str(n20))
        entry7.insert(END,str(n10))
        entry8.insert(END,str(n5))
        entry9.insert(END,str(n2))
        entry10.insert(END,str(n1))
    button1=Button(top,command=calculate,text='Calculate',fg='white',bg='blue')



    label3.place(x=200,y=50)
    label4.place(x=180,y=200)
    label5.place(x=180,y=230)
    label6.place(x=180,y=260)
    label7.place(x=180,y=290)
    label8.place(x=180,y=320)
    label9.place(x=180,y=350)
    label10.place(x=180,y=380)


    entry.place(x=200,y=80)
    entry4.place(x=270,y=200)
    entry5.place(x=270,y=230)
    entry6.place(x=270,y=260)
    entry7.place(x=270,y=290)
    entry8.place(x=270,y=320)
    entry9.place(x=270,y=350)
    entry10.place(x=270,y=380)

    button1.place(x=240,y=120)

    top.mainloop()

window.mainloop()
               
        
