from tkinter import *
import tkinter.font as font
import random

window = Tk()
window.title("virus")
window.geometry("600x300")
window.configure(background = "SteelBlue2")

options = ["rock", "paper", "scissors"]
plejerskor = 0
kompjuterskor = 0
def gam(a):
    global options
    print(a)
    kompjuter = random.choice(options)
    if kompjuter==a:
        thisisancraftingtable.config(text = "tie mhm")
    if kompjuter


banana = Label(text = "rok peper sissors")
banana.pack()
thisisancraftingtable = Label(text = "gam")
thisisancraftingtable.pack()
waterbucketRELEASE = Button(text = "rok", command = lambda:gam("rok"))
waterbucketRELEASE.place(x = 240, y = 145)
button1 = Button(text = "peper", command = lambda:gam("peper"))
button1.place(x = 290, y = 145)
sisors = Button(text = "sisor", command = lambda:gam("sisors"))
sisors.place(x = 340, y = 145)
noes = Label(text = "skor plejer = 0")
noes.place(x= 290, y = 190)
jes  = Label(text = "skor kompjuter = 0")
jes.place(x = 290, y = 210)


window.mainloop()