import tkinter as tk 
from tkinter import *
import time
import random
tkinter_colors = [
    "snow", "ghost white", "white smoke", "gainsboro", "floral white",
    "old lace", "linen", "antique white", "papaya whip", "blanched almond",
    "bisque", "peach puff", "navajo white", "lemon chiffon", "mint cream",
    "azure", "alice blue", "lavender", "lavender blush", "misty rose",
    "dark slate gray", "dim gray", "slate gray", "light slate gray",
    "gray", "light grey", "midnight blue", "navy", "cornflower blue",
    "dark slate blue", "slate blue", "medium slate blue", "light slate blue",
    "medium blue", "royal blue", "blue", "dodger blue", "deep sky blue",
    "sky blue", "light sky blue", "steel blue", "light steel blue",
    "light blue", "powder blue", "pale turquoise", "dark turquoise",
    "medium turquoise", "turquoise", "cyan", "light cyan",
    "cadet blue", "medium aquamarine", "aquamarine", "dark green",
    "dark olive green", "dark sea green", "sea green", "medium sea green",
    "light sea green", "pale green", "spring green", "lawn green",
    "medium spring green", "green yellow", "lime green", "yellow green",
    "forest green", "olive drab", "dark khaki", "khaki", "pale goldenrod",
    "light goldenrod yellow", "light yellow", "yellow", "gold",
    "light goldenrod", "goldenrod", "dark goldenrod", "rosy brown",
    "indian red", "saddle brown", "sienna", "peru", "burlywood",
    "beige", "wheat", "sandy brown", "tan", "chocolate", "firebrick",
    "brown", "dark salmon", "salmon", "light salmon", "orange",
    "dark orange", "coral", "light coral", "tomato", "orange red",
    "red", "hot pink", "deep pink", "pink", "light pink",
    "pale violet red", "maroon", "medium violet red", "violet red",
    "medium orchid", "dark orchid", "dark violet", "blue violet",
    "purple", "medium purple", "thistle"
]



niveau = 1
niv_bar= 0
nombre_de_click = 0
sec = 0


fen = Tk()
fen.geometry("200x200")
fen.resizable(False,False)
fen.config(background="#F4DF4E",cursor="cross")

def count():
    global nombre_de_click
    global sec
    global score
    if niveau != 12:
        sec+=1
        counter.config(text=f"{sec}s")
        fen.after(1000,count)
   

def start():
    global sec
    btn_s.place(x=-100,y=-100)
    pan.config(text="0")
    counter.place(x=0,y=45)
    sec -= sec
    counter.config(text=f"0")



    count()
    
    



def click():
    aff()
    diff_bar()
    ges_niv()
    affniv()

def affniv():
    global aff_niv
    level.config(text=f"Niveau {niveau}")




def ges_niv():
    global nombre_de_click
    global niveau
    global niv_bar
    if nombre_de_click == 10:
            niv_bar -= niv_bar
            bar.config(width=0)
            niveau += 1
            res = random.choice(tkinter_colors)
            fen.config(background=res)
            pan.config(background=res)
            
            
    if nombre_de_click == 21:
            niv_bar -= niv_bar
            bar.config(width=0)
            niveau += 1
            res = random.choice(tkinter_colors)
            fen.config(background=res)
            pan.config(background=res)

    if nombre_de_click == 32:
            niv_bar -= niv_bar
            bar.config(width=0)
            niveau += 1    
            res = random.choice(tkinter_colors)
            fen.config(background=res)
            pan.config(background=res)
        
    if nombre_de_click == 45:
            niv_bar -= niv_bar
            bar.config(width=0)
            niveau += 1    
            res = random.choice(tkinter_colors)
            fen.config(background=res)
            pan.config(background=res)
    
    if nombre_de_click == 62:
            niv_bar -= niv_bar
            bar.config(width=0)
            niveau += 1    
            res = random.choice(tkinter_colors)
            fen.config(background=res)
            pan.config(background=res)
   
    if nombre_de_click == 82:
            niv_bar -= niv_bar
            bar.config(width=0)
            niveau += 1
            res = random.choice(tkinter_colors)
            fen.config(background=res)
            pan.config(background=res)
    if nombre_de_click == 107:
            niv_bar -= niv_bar
            bar.config(width=0)
            niveau += 1     
            res = random.choice(tkinter_colors)
            fen.config(background=res)
            pan.config(background=res)  
   
    if nombre_de_click == 140:
            niv_bar -= niv_bar
            bar.config(width=0)
            niveau += 1
            res = random.choice(tkinter_colors)
            fen.config(background=res)
            pan.config(background=res)

    if nombre_de_click == 190:
            niv_bar -= niv_bar
            bar.config(width=0)
            niveau += 1
            res = random.choice(tkinter_colors)
            fen.config(background=res)
            pan.config(background=res)
   
    if nombre_de_click == 300:
            niv_bar -= niv_bar
            bar.config(width=0)
            niveau += 1    
            res = random.choice(tkinter_colors)
            fen.config(background=res)
            pan.config(background=res)   

    if nombre_de_click == 500:
            niv_bar -= niv_bar
            bar.config(width=0)
            niveau += 1    
            res = random.choice(tkinter_colors)
            fen.config(background=res)
            pan.config(background=res)   
 




def aff():
    global niv_bar
    global diff
    global niveau
    global nombre_de_click
    global aff_niv
    global sec
    nombre_de_click += 1
    pan.config(text=nombre_de_click)



    
def diff_bar():
    global nombre_de_click
    global niv_bar
    global niveau
    global score
    if niveau == 1 :
        niv_bar += 20
        bar.config(width=niv_bar)
    if niveau == 2 :
        niv_bar += 19
        bar.config(width=niv_bar)
    if niveau == 3 :
        niv_bar += 18
        bar.config(width=niv_bar)
    if niveau == 4 :
        niv_bar += 15
        bar.config(width=niv_bar)
    if niveau == 5 :
        niv_bar += 12
        bar.config(width=niv_bar)
    if niveau == 6 :
        niv_bar += 10
        bar.config(width=niv_bar)
    if niveau == 7 :
        niv_bar += 8
        bar.config(width=niv_bar)
    if niveau == 8 :
        niv_bar += 6
        bar.config(width=niv_bar)
    if niveau == 9 :
        niv_bar += 4
        bar.config(width=niv_bar)
    if niveau == 10 :
        niv_bar += 2
        bar.config(width=niv_bar)
    if niveau == 11 :
        niv_bar += 1
        bar.config(width=niv_bar)
    if niveau == 12 :
        pan.config(text="Winner!")
        counter.place(x=-100,y=-100)
        btn_s.place(x=60,y=120)
        nombre_de_click -= nombre_de_click 
        niveau -= niveau-1
        score = Label(fen,font=("Arial",8),text=f"Meilleur score {sec}s",relief="sunken")
        score.place(x=0,y=75)
        
       

   

        


btn_click = Button(fen,font=("Impact",20), text="click !", background="#0D5EA6",activebackground="grey",command=click)
btn_click.place(x=60,y=120)


btn_s = Button(fen,font=("Impact",20), text="Start !", background="#0D5EA6",activebackground="grey", command=start)
btn_s.place(x=60,y=120)




pan = Label(fen,text="0",font=("Monocraft",25),width=8,height=2,background="#F4DF4E")
pan.place(x=10,y=10)



bar = Canvas(fen,width=0,height=20,background="#0D5EA6")
bar.place(x=0, y=0)

level = Label(fen,font=("Arial",8),text="Niveau 1",relief="sunken")
level.place(x=-5,y=25)


counter = Label(fen,text="0",font=("Monocraft",10),relief="sunken")
counter.place(x=0,y=45)




fen.title("Monaco")

fen.mainloop()
