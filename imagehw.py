from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

window = Tk()
window.title("My Memories")
window.geometry("400x420")

title = Label(window, text="My Photo Album", fg="white", bg="purple", width=40)
title.pack(pady=10)

# Raw string (r"...") prevents \U and \t from being treated as escape sequences
img_path = r"C:\Users\Danie\OneDrive\Pictures\Screenshots\Screenshot 2026-12-05 150732.png"
img_file = Image.open(img_path)
img_file = img_file.resize((300, 180))
photo = ImageTk.PhotoImage(img_file)

# Keep a reference on the label so garbage collection never clears the image
pic = Label(window, image=photo)
pic.image = photo
pic.pack(pady=5)


def show_message():
    messagebox.showinfo("About Me", "Hi my name is Daniel and I am from Australia")


msg_btn = Button(window, text="My Name", bg="blue", fg="white", command=show_message)
msg_btn.pack(pady=5)


def show_details():
    top = Toplevel(window)
    top.title("About me")
    top.geometry("260x120")

    info = Label(top, text="I am 14 years old attending Xavier College next year.", wraplength=240)
    info.pack(pady=10)

    place = Label(top, text="I love to play basketball and I play for Bulleen Boomers.", wraplength=240)
    place.pack()


details_btn = Button(window, text="See Details", bg="green", fg="white", command=show_details)
details_btn.pack(pady=5)

window.mainloop()