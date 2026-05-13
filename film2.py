from tkinter import *

# ventana principal
root = Tk()
root.title("Film Dialogue Analysis")
root.geometry("1500x900")
root.config(bg="#f5f5f5")


# HEADER


header = Frame(root, bg="white", height=80)
header.pack(fill=X)

titulo = Label(
    header,
    text="🎬 Film Dialogue Analysis",
    bg="white",
    fg="#1f2937",
    font=("Arial", 16, "bold")
)
titulo.place(x=520, y=15)

# menu
Label(header, text="Inicio", bg="white").place(x=1260, y=20)
Label(header, text="Explorar", bg="white").place(x=1310, y=20)
Label(header, text="Películas", bg="white").place(x=1380, y=20)

# buscador
busqueda = Entry(root, font=("Arial", 12))
busqueda.place(x=500, y=45, width=900, height=32)
busqueda.insert(0, " Busca películas")


sidebar = Frame(root, bg="#eeeeee", width=170)
sidebar.pack(side=LEFT, fill=Y)

Label(
    sidebar,
    text="Filtros",
    bg="#eeeeee",
    font=("Arial", 11, "bold")
).place(x=15, y=25)

Label(
    sidebar,
    text="Limpiar filtros",
    bg="#eeeeee",
    fg="#0891b2"
).place(x=90, y=25)

# filtros activos
Label(sidebar, text="Drama", bg="#bae6fd").place(x=15, y=60)
Label(sidebar, text="2000-2010", bg="#bae6fd").place(x=15, y=90)

# genero
Label(
    sidebar,
    text="Por Género",
    bg="#eeeeee",
    font=("Arial", 11)
).place(x=15, y=140)

generos = ["Acción", "Comedia", "Drama", "Horror"]

y = 170
for g in generos:
    Checkbutton(sidebar, text=g, bg="#eeeeee").place(x=15, y=y)
    y += 25

# slider
Label(
    sidebar,
    text="Por Año",
    bg="#eeeeee",
    font=("Arial", 11)
).place(x=15, y=300)

Scale(
    sidebar,
    from_=1900,
    to=2026,
    orient=HORIZONTAL,
    length=120,
    bg="#eeeeee"
).place(x=15, y=330)

# tipo pelicula
Label(
    sidebar,
    text="Tipo de Película",
    bg="#eeeeee",
    font=("Arial", 11)
).place(x=15, y=410)

Checkbutton(sidebar, text="Live action", bg="#eeeeee").place(x=15, y=440)
Checkbutton(sidebar, text="Infantil", bg="#eeeeee").place(x=15, y=465)

# MAIN 


main = Frame(root, bg="#f5f5f5")
main.pack(fill=BOTH, expand=True)

# breadcrumb
Label(
    main,
    text="Inicio  /  Resultados",
    bg="#f5f5f5",
    fg="gray",
    font=("Arial", 9)
).place(x=20, y=15)

# alerta
alerta = Frame(main, bg="#e6f7fb", height=40)
alerta.place(x=20, y=40, width=890)

Label(
    alerta,
    text="ⓘ  Los gráficos cambian automáticamente cuando modificás los filtros",
    bg="#e6f7fb",
    fg="#0369a1",
    font=("Arial", 9)
).place(x=10, y=10)


# FILTROS 

filtros = Frame(main, bg="white", bd=1, relief="solid")
filtros.place(x=20, y=95, width=890, height=120)

Label(
    filtros,
    text="Filtros aplicados",
    bg="white",
    font=("Arial", 12, "bold")
).place(x=15, y=15)

Label(
    filtros,
    text="↻ Limpiar todo",
    bg="white",
    fg="#0891b2"
).place(x=790, y=15)

tags = [
    "Género: Drama",
    "Género: Comedia",
    "Año: 2000-2010",
    "Tipo: Live action"
]

x = 15

for t in tags:
    Label(
        filtros,
        text=t + "   ✕",
        bg="#bae6fd",
        fg="#0369a1",
        padx=10,
        pady=5
    ).place(x=x, y=50)

    x += 130

Label(
    filtros,
    text="347 películas",
    bg="white",
    fg="gray"
).place(x=15, y=88)


# GRAFICO 

grafico = Frame(main, bg="white", bd=1, relief="solid")
grafico.place(x=20, y=235, width=890, height=310)

Label(
    grafico,
    text="Quién habla más",
    bg="white",
    font=("Arial", 20, "bold")
).place(x=20, y=20)

Label(
    grafico,
    text="Drama y Comedia · 2000-2010",
    bg="white",
    fg="gray"
).place(x=20, y=60)

Label(
    grafico,
    text="347 pelis",
    bg="#e6f7fb",
    fg="#0369a1",
    padx=15,
    pady=8
).place(x=800, y=30)

# hombres
Label(
    grafico,
    text=" Hombres",
    bg="white",
    font=("Arial", 11, "bold")
).place(x=20, y=100)

Canvas(
    grafico,
    width=850,
    height=40,
    bg="#d1d5db",
    highlightthickness=0
).place(x=20, y=130)

Canvas(
    grafico,
    width=630,
    height=40,
    bg="#0891b2",
    highlightthickness=0
).place(x=20, y=130)

Label(
    grafico,
    text="2,589 líneas",
    bg="#0891b2",
    fg="white",
    font=("Arial", 10, "bold")
).place(x=580, y=140)

Label(
    grafico,
    text="74%",
    bg="white",
    fg="#0891b2",
    font=("Arial", 14, "bold")
).place(x=835, y=100)

# mujeres
Label(
    grafico,
    text="Mujeres",
    bg="white",
    font=("Arial", 11, "bold")
).place(x=20, y=190)

Canvas(
    grafico,
    width=850,
    height=40,
    bg="#d1d5db",
    highlightthickness=0
).place(x=20, y=220)

Canvas(
    grafico,
    width=220,
    height=40,
    bg="#6b7280",
    highlightthickness=0
).place(x=20, y=220)

Label(
    grafico,
    text="910 líneas",
    bg="#6b7280",
    fg="white",
    font=("Arial", 10, "bold")
).place(x=180, y=230)

Label(
    grafico,
    text="26%",
    bg="white",
    fg="#374151",
    font=("Arial", 14, "bold")
).place(x=835, y=190)

Label(
    grafico,
    text="Los hombres tienen casi 3 veces más líneas que las mujeres en estas películas.",
    bg="white",
    fg="#374151",
    font=("Arial", 9)
).place(x=20, y=280)

# TARJETAS INFERIORES
# card 1
card1 = Frame(main, bg="white", bd=1, relief="solid")
card1.place(x=20, y=565, width=435, height=165)

Label(
    card1,
    text=" Por Género Cinematográfico",
    bg="white",
    font=("Arial", 11, "bold")
).place(x=15, y=15)

Label(card1, text="Drama", bg="white").place(x=15, y=50)

Canvas(
    card1,
    width=400,
    height=20,
    bg="#d1d5db",
    highlightthickness=0
).place(x=15, y=75)

Canvas(
    card1,
    width=270,
    height=20,
    bg="#0891b2",
    highlightthickness=0
).place(x=15, y=75)

Label(card1, text="68%", bg="white").place(x=390, y=50)

Label(card1, text="Comedia", bg="white").place(x=15, y=105)

Canvas(
    card1,
    width=400,
    height=20,
    bg="#d1d5db",
    highlightthickness=0
).place(x=15, y=130)

Canvas(
    card1,
    width=330,
    height=20,
    bg="#0891b2",
    highlightthickness=0
).place(x=15, y=130)

Label(card1, text="82%", bg="white").place(x=390, y=105)

# card 2
card2 = Frame(main, bg="white", bd=1, relief="solid")
card2.place(x=475, y=565, width=435, height=165)

Label(
    card2,
    text="📈 Tendencia Temporal",
    bg="white",
    font=("Arial", 11, "bold")
).place(x=15, y=15)

Label(card2, text="2000-2003", bg="white").place(x=15, y=50)

Canvas(
    card2,
    width=400,
    height=20,
    bg="#d1d5db",
    highlightthickness=0
).place(x=15, y=75)

Canvas(
    card2,
    width=305,
    height=20,
    bg="#0891b2",
    highlightthickness=0
).place(x=15, y=75)

Label(card2, text="76%", bg="white").place(x=390, y=50)

Label(card2, text="2007-2010", bg="white").place(x=15, y=105)

Canvas(
    card2,
    width=400,
    height=20,
    bg="#d1d5db",
    highlightthickness=0
).place(x=15, y=130)

Canvas(
    card2,
    width=290,
    height=20,
    bg="#0891b2",
    highlightthickness=0
).place(x=15, y=130)

Label(card2, text="72%", bg="white").place(x=390, y=105)

footer = Frame(main, bg="white", bd=1, relief="solid")
footer.place(x=20, y=755, width=890, height=90)

Label(
    footer,
    text="¿Querés explorar otros datos?",
    bg="white",
    font=("Arial", 11)
).place(x=340, y=15)

Button(
    footer,
    text="Ver más",
    bg="#0891b2",
    fg="white",
    relief="flat",
    padx=20,
    pady=8
).place(x=410, y=45)

root.mainloop()