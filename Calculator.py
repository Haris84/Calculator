from tkinter import *

        

def solve(event):    
       global value
       Input = event.widget.cget("text")
       print(Input)
       
       if Input == "=":
            try:
                result = eval(value.get())
                value.set(str(result))
            except:
                value.set("Error")

       elif Input == "C":
            value.set("")

       elif Input == "CE":
            current = value.get()
            value.set(current[:-1])

       else:
            if value.get() == "Error":
                value.set("")
            value.set(value.get() + Input)
            
root = Tk()
root.geometry("1080x1920")
root.title("Calculator")
root.configure(bg="grey")

# Calculator Frame
mainf = Frame(root, bg="#1c2127", width=500, height=800)
mainf.pack(padx=50, pady=40)

        
        
#Entry
value = StringVar()
value.set("")
entry = Entry(mainf, textvar=value, bg="#0f131a", font=("Arial", 28), fg="white")
entry.pack(fill=X, padx=60, ipady=30, pady=10)

# Uprow Frame
uprow = Frame(mainf, bg="#1c2127")
uprow.pack(side="top", padx=60, fill=X)
 
divide = Button(uprow, text="/", bg="#F88400", fg="white", font=("Segoe UI", 28))
divide.pack(side="right", ipadx=35, ipady=6, pady=4, padx=2)
divide.bind("<Button-1>", solve)
        
C = Button(uprow, text="C", bg="#59606a", fg="white", font=("Segoe UI", 28))
C.pack(side="left", ipadx=30, ipady=6, padx=4, pady=10)
C.bind("<Button-1>", solve)
 
CE = Button(uprow, text="CE", bg="#59606a", fg="white", font=("Segoe UI", 28))
CE.pack(side="left", ipadx=20, ipady=6, padx=5, pady=10)
CE.bind("<Button-1>", solve)
 
cross = Button(uprow, text="X", bg="#59606a", fg="white", font=("Segoe UI", 28))
cross.pack(side="left", ipadx=30, ipady=6, pady=10)
cross.bind("<Button-1>", solve)
        
# First row Frame
row1 = Frame(mainf, bg="#1c2127")
row1.pack(side="top", fill=X, padx=60)
        
multiply = Button(row1, text="*", bg="#F88400", fg="white", font=("Segoe UI", 28))
multiply.pack(side="right", ipadx=34, ipady=6, pady=3, padx=2)
multiply.bind("<Button-1>", solve)

seven = Button(row1, text="7", bg="#24282f", fg="white", font=("Segoe UI", 28))
seven.pack(side="left", ipadx=31, ipady=6, padx=3, pady=3)
seven.bind("<Button-1>", solve)

eight = Button(row1, text="8", bg="#24282f", fg="white", font=("Segoe UI", 28))
eight.pack(side="left", ipadx=30, ipady=6, padx=8, pady=3)
eight.bind("<Button-1>", solve)

nine = Button(row1, text="9", bg="#24282f", fg="white", font=("Segoe UI", 28))
nine.pack(side="left", ipadx=30, ipady=6, pady=3)
nine.bind("<Button-1>", solve)

# Second row Frame
row2 = Frame(mainf, bg="#1c2127")
row2.pack(side="top", fill=X, padx=60)
        
subtraction = Button(row2, text="-", bg="#ef770e", fg="white", font=("Segoe UI", 28))
subtraction.pack(side="right", ipadx=34, ipady=6, pady=10, padx=2)
subtraction.bind("<Button-1>", solve)

four = Button(row2, text="4", bg="#24282f", fg="white", font=("Segoe UI", 28))
four.pack(side="left", ipadx=31, ipady=6, padx=3, pady=10)
four.bind("<Button-1>", solve)

five = Button(row2, text="5", bg="#24282f", fg="white", font=("Segoe UI", 28))
five.pack(side="left", ipadx=30, ipady=6, padx=8, pady=10)
five.bind("<Button-1>", solve)

six = Button(row2, text="6", bg="#24282f", fg="white", font=("Segoe UI", 28))
six.pack(side="left", ipadx=30, ipady=6, pady=10)
six.bind("<Button-1>", solve)

# Third row Frame
row3 = Frame(mainf, bg="#1c2127")
row3.pack(side="top", fill=X, padx=60)

sum = Button(row3, text="+", bg="#ef770e", fg="white", font=("Segoe UI", 28))
sum.pack(side="right", ipadx=30, ipady=5, pady=10, padx=2)
sum.bind("<Button-1>", solve)
        
one = Button(row3, text="1", bg="#24282f", fg="white", font=("Segoe UI", 28))
one.pack(side="left",  ipadx=30, ipady=6, padx=3, pady=10)
one.bind("<Button-1>", solve)

tow = Button(row3, text="2", bg="#24282f", fg="white", font=("Segoe UI", 28))
tow.pack(side="left",  ipadx=30, ipady=6, padx=8, pady=10)
tow.bind("<Button-1>", solve)

three = Button(row3, text="3", bg="#24282f", fg="white", font=("Segoe UI", 28))
three.pack(side="left",  ipadx=30, ipady=6, pady=10)
three.bind("<Button-1>", solve)

# Fourth row Frame
row4 = Frame(mainf, bg="#1c2127")
row4.pack(side="top", fill=X, padx=60)
        
equal = Button(row4, text="=", bg="#ef770e", fg="white", font=("Segoe UI", 28))
equal.pack(side="right", ipadx=30, ipady=5, padx=2, pady=10)
equal.bind("<Button-1>", solve)
        
zero = Button(row4, text="0", bg="#24282f", fg="white", font=("Segoe UI", 28))
zero.pack(side="left", ipadx=92, ipady=6, padx=3, pady=10)
zero.bind("<Button-1>", solve)

dot = Button(row4, text=".", bg="#24282f", fg="white", font=("Segoe UI", 28))
dot.pack(side="left",  ipadx=36, ipady=6, pady=10, padx=5)
dot.bind("<Button-1>", solve)
        
endgab = Frame(mainf, bg="#1c2127")
endgab.pack(side="bottom" , fill=X, ipady=10)

        
        
        
root.mainloop()
