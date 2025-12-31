import tkinter as tk
def press(v):
    entry.insert(tk.END, v)
def clear():
    entry.delete(0,tk.END)
def calc():
    try:
        result=eval(entry.get())
        entry.delete(0,tk.END)
        entry.insert(0,result)
    except:
        entry.delete(0,tk.END)
        entry.insert(0,"Error")
root=tk.Tk()
root.title("calculator")
root.configure(bg="#1e1e1e")
root.resizable(False,False)
entry=tk.Entry(root,font=("segeo UI",20),
               bg="#2d2d2d",fg="white",
               bd=0,justify="right")
entry.grid(row=0,column=0,columnspan=4,padx=12,pady=12,ipady=10)
buttons=[
    "9","8","7","/",
    "6","5","4","*",
    "3","2","1","-",
    "0",".","=","+"
]
r=1
c=0
for b in buttons:
    cmd=calc if b=="=" else lambda x=b:press(x)
    tk.Button(root,text=b,command=cmd,
              font=("segeo UI",14),
              width=5,height=2,
              bg="#ff9500" if b in "+-*/=" else "#3a3a3a",
              fg="white",bd=0).grid(row=r,column=c,padx=6,pady=6)
    c+=1
    if c==4:
        c=0
        r+=1
tk.Button(root,text="c",command=clear,
          font=("segeo UI",14),
          bg="#ff3b3b",fg="white",
          bd=0,width=22,height=2)\
.grid(row=r,column=0,columnspan=4,pady=8)
root.mainloop()

