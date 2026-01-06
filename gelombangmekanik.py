#library yg dipakai
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import tkinter as tk
from tkinter import ttk

# parameter awal
A = 0.009
f = 1.0
panjang_gel = 0.2
mode = "both"

L = 1.0
N = 400
dt = 1/60

x = np.linspace(0, L, N)

# setup grafik
fig, ax = plt.subplots(figsize=(8, 4))
garis1, = ax.plot([], [], label="Gel. Berjalan")
garis2, = ax.plot([], [],  label="Gel. Berdiri")

ax.set_xlim(0, L)
ax.set_ylim(-0.2, 0.2)
ax.set_xlabel("x (m)")
ax.set_ylabel("y (m)")
ax.set_title("Simulasi Gelombang Mekanik")
ax.legend()
ax.grid(True)

# Rumus yg dipakai
def update(frame):
    t = frame * dt

    k = 2 * np.pi / panjang_gel
    omega = 2 * np.pi * f

    y_jalan = A * np.sin(k * x - omega * t)
    y_diam = 2 * A * np.sin(k * x) * np.cos(omega * t)

    if mode == "berjalan":
        garis1.set_data(x, y_jalan)
        garis2.set_data([], [])
    elif mode == "berdiri":
        garis1.set_data([], [])
        garis2.set_data(x, y_diam)
    else:
        garis1.set_data(x, y_jalan)
        garis2.set_data(x, y_diam)

    return garis1, garis2

ani = FuncAnimation(fig, update, interval=dt*1000)

# cp
root = tk.Tk()
root.title("Control Panel")

def set_A(val):
    global A
    A = float(val)

def set_f(val):
    global f
    f = float(val)

def set_panjang_gel(val):
    global panjang_gel
    panjang_gel = float(val)

def set_mode(event):
    global mode
    mode = mode_box.get()

ttk.Label(root, text="Amplitudo").pack()
ttk.Scale(root, from_=0.005, to=0.05,
          orient="horizontal", command=set_A).pack(fill="x")

ttk.Label(root, text="Frekuensi (Hz)").pack()
ttk.Scale(root, from_=0.5, to=5,
          orient="horizontal", command=set_f).pack(fill="x")

ttk.Label(root, text="Panjang Gelombang").pack()
ttk.Scale(root, from_=0.1, to=0.5,
          orient="horizontal", command=set_panjang_gel).pack(fill="x")

ttk.Label(root, text="Mode").pack()
mode_box = ttk.Combobox(root, values=["berjalan", "berdiri", "both"])
mode_box.set(mode)
mode_box.bind("<<ComboboxSelected>>", set_mode)
mode_box.pack()

plt.show(block=False)
root.mainloop()
