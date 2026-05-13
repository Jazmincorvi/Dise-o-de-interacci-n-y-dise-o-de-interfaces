from tkinter import *

root = Tk()
root.title("Film Dialogue Analysis")
root.geometry("1500x900")
root.config(bg="#f5f5f5")

# HEADER

header = Frame(root, bg="white", height=80)
header.pack(fill=X)

Label(
    header,
    text="🎬 Film Dialogue Analysis",
    bg="white",
    font=("Arial", 16, "bold")
).place(x=520, y=15)

Entry(root).place(x=500, y=45, width=900, height=30)

# SIDEBAR

sidebar = Frame(root, bg="#eeeeee", width=170)
sidebar.pack(side=LEFT, fill=Y)

Label(sidebar, text="Filtros", bg="#eeeeee",
      font=("Arial", 11, "bold")).place(x=15, y=20)

Label(sidebar, text="Drama", bg="#bae6fd").place(x=15, y=60)
Label(sidebar, text="2000-2010", bg="#bae6fd").place(x=15, y=90)

Label(sidebar, text="Por Género",
      bg="#eeeeee").place(x=15, y=150)

generos = ["Acción", "Comedia", "Drama", "Horror"]

y = 180
for g in generos:
    Checkbutton(sidebar, text=g,
                bg="#eeeeee").place(x=15, y=y)
    y += 25

Label(sidebar, text="Por Año",
      bg="#eeeeee").place(x=15, y=300)

Scale(sidebar,
      from_=1900,
      to=2026,
      orient=HORIZONTAL,
      bg="#eeeeee",
      length=120).place(x=15, y=330)

Label(sidebar, text="Tipo de Película",
      bg="#eeeeee").place(x=15, y=410)

Checkbutton(sidebar, text="Live action",
            bg="#eeeeee").place(x=15, y=440)

Checkbutton(sidebar, text="Infantil",
            bg="#eeeeee").place(x=15, y=465)

# MAIN

main = Frame(root, bg="#f5f5f5")
main.pack(fill=BOTH, expand=True)

Label(main,
      text="← Volver",
      bg="#f5f5f5",
      fg="#374151").place(x=20, y=20)

Label(main,
      text="Inicio / Explorar / Drama y Comedia / Resultados",
      bg="#f5f5f5",
      fg="gray").place(x=20, y=50)


# CARD PRINCIPAL

card = Frame(main, bg="white", bd=1, relief="solid")
card.place(x=20, y=90, width=590, height=340)

Label(card,
      text="Quién habla más",
      bg="white",
      font=("Arial", 18, "bold")).place(x=20, y=20)

Label(card,
      text="Drama y Comedia · 2000-2010",
      bg="white",
      fg="gray").place(x=20, y=55)

Label(card,
      text="347 pelis",
      bg="#e6f7fb",
      fg="#0369a1",
      padx=10,
      pady=5).place(x=500, y=25)

# hombres
Label(card,
      text=" Hombres",
      bg="white",
      font=("Arial", 11, "bold")).place(x=20, y=100)

Canvas(card,
       width=540,
       height=40,
       bg="#d1d5db",
       highlightthickness=0).place(x=20, y=130)

Canvas(card,
       width=400,
       height=40,
       bg="#0891b2",
       highlightthickness=0).place(x=20, y=130)

Label(card,
      text="74%",
      bg="white",
      fg="#0891b2",
      font=("Arial", 14, "bold")).place(x=520, y=100)

# mujeres
Label(card,
      text=" Mujeres",
      bg="white",
      font=("Arial", 11, "bold")).place(x=20, y=200)

Canvas(card,
       width=540,
       height=40,
       bg="#d1d5db",
       highlightthickness=0).place(x=20, y=230)

Canvas(card,
       width=150,
       height=40,
       bg="#6b7280",
       highlightthickness=0).place(x=20, y=230)

Label(card,
      text="26%",
      bg="white",
      fg="#374151",
      font=("Arial", 14, "bold")).place(x=520, y=200)

Label(card,
      text="Los hombres tienen casi 3 veces más líneas.",
      bg="white",
      fg="gray").place(x=20, y=300)


# HISTORIAL

historial = Frame(main, bg="white", bd=1, relief="solid")
historial.place(x=630, y=90, width=290, height=220)

Label(historial,
      text="Viste hace poco",
      bg="white",
      font=("Arial", 12, "bold")).place(x=15, y=15)

items = [
    "Drama y Comedia 2000-2010",
    "Acción década 1990",
    "Horror Live action"
]

y = 60

for item in items:

    caja = Frame(historial, bg="#f9fafb",
                 bd=1, relief="solid")

    caja.place(x=15, y=y, width=240, height=50)

    Label(caja,
          text=item,
          bg="#f9fafb").place(x=10, y=15)

    y += 60

# CARDS PEQUEÑAS


for i in range(2):

    c = Frame(main, bg="white",
              bd=1, relief="solid")

    c.place(x=20 + (i * 310),
            y=450,
            width=290,
            height=150)

    Label(c,
          text="Gráfico",
          bg="white",
          font=("Arial", 11, "bold")).place(x=15, y=15)

    Canvas(c,
           width=230,
           height=20,
           bg="#d1d5db",
           highlightthickness=0).place(x=15, y=60)

    Canvas(c,
           width=160,
           height=20,
           bg="#0891b2",
           highlightthickness=0).place(x=15, y=60)


explorar = Frame(main, bg="#eef7f8",
                 bd=1, relief="solid")

explorar.place(x=20, y=630,
               width=900,
               height=220)

Label(explorar,
      text="✨ Seguí explorando",
      bg="#eef7f8",
      font=("Arial", 18, "bold")).place(x=20, y=20)

cards = [
    "Películas más taquilleras",
    "Análisis por edad",
    "Evolución 1980-2020"
]

x = 20

for texto in cards:

    box = Frame(explorar,
                bg="white",
                bd=1,
                relief="solid")

    box.place(x=x, y=90,
              width=260,
              height=110)

    Label(box,
          text=texto,
          bg="white",
          font=("Arial", 11, "bold")).place(x=15, y=40)

    x += 280

root.mainloop()