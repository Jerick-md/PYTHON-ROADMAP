import random
import tkinter as tk

w = tk.Tk()
w.title('Random Number')
w.geometry('500x500')

tk.Label(w, text='Radom Number', bg='black', fg='white', font=('Arial', 15)).pack(pady=10)

def onclick():
    
    num = random.randint(1,1000)
    label.config(text=f"{num}")

tk.Button(
    w, text='Randomize', font=('Arial', 14),
    command=onclick
).pack(pady=10)

label = tk.Label(w, text='Result', font=('Arial', 12))
label.pack(pady=10)

text = tk.Text(w, height=5, width=30)
text.pack()
text.insert("1.0", 'Type here...')
print(text.get("1.0", "end-1c"))
text.delete("1.0", tk.END)

tk.Label(w, text="Name").pack(side="top", pady=8)
# For a separate container:
frame = tk.Frame(w)
frame.pack()
tk.Label(frame, text="Age").grid(row=0, column=0)
tk.Entry(frame).grid(row=0, column=1)

tk.Label(frame, text="Name").grid(row=1, column=0)
tk.Entry(frame).grid(row=1, column=1)

agree = tk.BooleanVar()
tk.Checkbutton(w, text="Agree", variable=agree).pack()

choice = tk.StringVar(value="A")
for item in ["A", "B"]:
    tk.Radiobutton(w, text=item, variable=choice,
    value=item).pack()

scale = tk.Scale(w, from_=0, to=100, orient="horizontal")
scale.pack()

spin = tk.Spinbox(w, from_=1, to=10)
spin.pack()


w.mainloop()















