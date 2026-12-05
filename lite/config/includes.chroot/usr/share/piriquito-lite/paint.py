#!/usr/bin/env python3
import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox
from PIL import Image, ImageDraw

root = tk.Tk()
root.title("Piriquito Paint ツ")
root.geometry("900x650")
color = "#18263a"
size = tk.IntVar(value=5)
image = Image.new("RGB", (1200, 800), "white")
draw = ImageDraw.Draw(image)
last = None
def choose():
    global color
    result = colorchooser.askcolor(color=color)[1]
    if result: color = result
def down(event):
    global last
    last = (event.x, event.y)
def move(event):
    global last
    if last is None: return
    x, y = event.x, event.y
    canvas.create_line(*last, x, y, fill=color, width=size.get(), capstyle=tk.ROUND, smooth=True)
    draw.line((*last, x, y), fill=color, width=size.get(), joint="curve")
    last = (x, y)
def up(_):
    global last
    last = None
def clear():
    global image, draw
    canvas.delete("all")
    image = Image.new("RGB", (1200, 800), "white")
    draw = ImageDraw.Draw(image)
def save():
    path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("Imagem PNG", "*.png")])
    if path:
        image.save(path)
        messagebox.showinfo("Salvo", "Imagem salva com sucesso!")
bar = tk.Frame(root, bg="#dfe9fa")
bar.pack(fill="x")
tk.Button(bar, text="🎨 Cor", command=choose).pack(side="left")
tk.Label(bar, text="Tamanho", bg="#dfe9fa").pack(side="left")
tk.Scale(bar, from_=1, to=30, orient="horizontal", variable=size, bg="#dfe9fa").pack(side="left")
tk.Button(bar, text="Limpar", command=clear).pack(side="left")
tk.Button(bar, text="Salvar PNG", command=save).pack(side="left")
canvas = tk.Canvas(root, width=1200, height=800, bg="white", cursor="pencil")
canvas.pack(fill="both", expand=True)
canvas.bind("<Button-1>", down)
canvas.bind("<B1-Motion>", move)
canvas.bind("<ButtonRelease-1>", up)
root.mainloop()
