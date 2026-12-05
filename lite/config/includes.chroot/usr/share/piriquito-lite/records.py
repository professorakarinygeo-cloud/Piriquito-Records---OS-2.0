#!/usr/bin/env python3
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
import json

home = Path.home() / "Música" / "Piriquito Records"
home.mkdir(parents=True, exist_ok=True)
db = home / "catalogo.json"
try: items = json.loads(db.read_text(encoding="utf8"))
except (OSError, ValueError): items = []
root = tk.Tk()
root.title("Piriquito Records - App local")
root.geometry("720x480")
root.configure(bg="#15243e")
tk.Label(root, text="♫ PIRIQUITO RECORDS", font=("DejaVu Sans", 22, "bold"), fg="white", bg="#15243e").pack(pady=18)
tk.Label(root, text="Catálogo local de lançamentos (sem internet)", fg="#c7daef", bg="#15243e").pack()
frame = tk.Frame(root, bg="#15243e"); frame.pack(pady=12)
artist = tk.Entry(frame, width=25); artist.grid(row=0,column=1,padx=8,pady=5)
title = tk.Entry(frame, width=25); title.grid(row=1,column=1,padx=8,pady=5)
tk.Label(frame,text="Artista:", fg="white",bg="#15243e").grid(row=0,column=0)
tk.Label(frame,text="Música:", fg="white",bg="#15243e").grid(row=1,column=0)
listing = tk.Listbox(root,width=72,height=11); listing.pack(pady=8)
def refresh():
    listing.delete(0,tk.END)
    for x in items: listing.insert(tk.END, x["artist"]+" — "+x["title"])
def add():
    if not artist.get().strip() or not title.get().strip():
        messagebox.showwarning("Campos", "Preencha artista e música."); return
    items.append({"artist": artist.get().strip(), "title": title.get().strip()})
    db.write_text(json.dumps(items,ensure_ascii=False,indent=2), encoding="utf8")
    refresh()
    artist.delete(0,tk.END); title.delete(0,tk.END)
tk.Button(root,text="Adicionar ao catálogo", command=add,bg="#5de2b5").pack(pady=5)
tk.Label(root,text="Este aplicativo é local e não envia músicas a serviços de streaming.", fg="#c7daef",bg="#15243e").pack(pady=5)
refresh()
root.mainloop()
