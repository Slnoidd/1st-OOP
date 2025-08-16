import tkinter as tk

def tekan(tombol):
    entry.insert(tk.END, tombol)

def hitung():
    try:
        hasil = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(hasil))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def hapus():
    entry.delete(0, tk.END)

root = tk.Tk()
root.title("Kalkulator Havoc")
root.geometry("300x400")

entry = tk.Entry(root, font=('Arial', 20), bd=10, relief=tk.RIDGE, justify='right')
entry.pack(fill='both', padx=10, pady=10)

tombol = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+'],
]

for baris in tombol:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill='both')
    for teks in baris:
        if teks == '=':
            btn = tk.Button(frame, text=teks, font=('Arial', 18), command=hitung)
        else:
            btn = tk.Button(frame, text=teks, font=('Arial', 18), command=lambda t=teks: tekan(t))
        btn.pack(side='left', expand=True, fill='both')

btn_clear = tk.Button(root, text='C', font=('Arial', 18), bg='red', fg='white', command=hapus)
btn_clear.pack(fill='both', padx=10, pady=5)

root.mainloop()
