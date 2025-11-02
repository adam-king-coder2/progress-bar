import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title('progress bar')
root.geometry('400x300')

label = tk.Label(root,text = "update ongoing", font = ('arial',14))
label.pack(pady = 20)

progress = ttk.Progressbar(root,orient= 'horizontal',length = 300,mode = "determinate")
progress.pack(pady=25)

def start_progress():
    progress['value']=0
    progress['maximum']=100
    for i in range (101):
        progress['value']=i
        progress.update_idletasks()
        root.after(30)


start_button = tk.Button(root,text = 'start progress' , command = start_progress)
start_button.pack(pady=20)
root.mainloop()
