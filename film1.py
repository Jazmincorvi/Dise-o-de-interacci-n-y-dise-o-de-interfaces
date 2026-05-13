from tkinter import *

# ventana principal
root = Tk()
root.title("Film Dialogue Analysis")
root.geometry("1400x850")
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
titulo.place(x=500, y=15)

# menu
Label(header, text="Inicio", bg="white").place(x=1260, y=20)
Label(header, text="Explorar", bg="white").place(x=1310, y=20)
Label(header, text="Películas", bg="white").place(x=1380, y=20)

# buscador
busqueda = Entry(root, font=("Arial", 12))
busqueda.place(x=510, y=45, width=900, height=30)
busqueda.insert(0, " Busca películas")


# SIDEBAR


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

Checkbutton(sidebar, text="Acción", bg="#eeeeee").place(x=15, y=170)
Checkbutton(sidebar, text="Comedia", bg="#eeeeee").place(x=15, y=195)
Checkbutton(sidebar, text="Drama", bg="#eeeeee").place(x=15, y=220)
Checkbutton(sidebar, text="Horror", bg="#eeeeee").place(x=15, y=245)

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


# CONTENIDO PRINCIPAL


main = Frame(root, bg="#f5f5f5")
main.pack(fill=BOTH, expand=True)

# cuadro principal
hero = Frame(main, bg="#eef7f8", bd=1, relief="solid")
hero.place(x=20, y=30, width=890, height=280)

Label(
    hero,
    text="Análisis de Diálogos en 2,000 Películas",
    bg="#eef7f8",
    fg="#1f2937",
    font=("Arial", 22, "bold")
).place(x=30, y=35)

texto = """
Explora quién habla más en el cine basado en género,
edad y tipo de película.
"""

Label(
    hero,
    text=texto,
    bg="#eef7f8",
    fg="#4b5563",
    justify=LEFT,
    font=("Arial", 11)
).place(x=30, y=95)

Button(
    hero,
    text="Empieza aquí →",
    bg="#0891b2",
    fg="white",
    relief="flat",
    padx=15,
    pady=8
).place(x=30, y=155)

# tarjetas
datos = [
    ("2,000", "Películas"),
    ("22%", "Mujeres protagonistas"),
    ("82%", "Hombres roles top")
]

x = 30

for numero, texto in datos:

    card = Frame(hero, bg="white", bd=1, relief="solid")
    card.place(x=x, y=210, width=140, height=60)

    Label(
        card,
        text=numero,
        bg="white",
        fg="#0891b2",
        font=("Arial", 17, "bold")
    ).place(x=10, y=8)

    Label(
        card,
        text=texto,
        bg="white",
        fg="gray",
        font=("Arial", 8)
    ).place(x=10, y=35)

    x += 155

# ======================
# CATEGORIAS
# ======================

Label(
    main,
    text="Categorías Rápidas",
    bg="#f5f5f5",
    font=("Arial", 18, "bold")
).place(x=20, y=340)

categorias = [
    ("Por Género", "Acción, Drama"),
    ("Por Década", "1980s, 2000s"),
    ("Por Edad", "Rangos de edad"),
    ("Top Taquilla", "Películas famosas")
]

x = 20

for titulo_card, descripcion in categorias:

    card = Frame(main, bg="white", bd=1, relief="solid")
    card.place(x=x, y=390, width=210, height=110)

    Label(
        card,
        text=titulo_card,
        bg="white",
        font=("Arial", 11, "bold")
    ).place(x=15, y=50)

    Label(
        card,
        text=descripcion,
        bg="white",
        fg="gray",
        font=("Arial", 8)
    ).place(x=15, y=80)

    x += 225

# GRAFICO


grafico = Frame(main, bg="white", bd=1, relief="solid")
grafico.place(x=20, y=530, width=890, height=220)

Label(
    grafico,
    text="Acceso Directo a Exploración",
    bg="white",
    font=("Arial", 18, "bold")
).place(x=20, y=20)

Button(
    grafico,
    text="Ir a Explorar →",
    bg="#0891b2",
    fg="white",
    relief="flat"
).place(x=760, y=20)

# barras
Label(grafico, text="Hombres", bg="white").place(x=30, y=80)

Canvas(
    grafico,
    width=800,
    height=25,
    bg="#d1d5db",
    highlightthickness=0
).place(x=30, y=105)

Canvas(
    grafico,
    width=620,
    height=25,
    bg="#0891b2",
    highlightthickness=0
).place(x=30, y=105)

Label(grafico, text="78%", bg="white").place(x=835, y=80)

Label(grafico, text="Mujeres", bg="white").place(x=30, y=150)

Canvas(
    grafico,
    width=800,
    height=25,
    bg="#d1d5db",
    highlightthickness=0
).place(x=30, y=175)

Canvas(
    grafico,
    width=180,
    height=25,
    bg="#94a3b8",
    highlightthickness=0
).place(x=30, y=175)

Label(grafico, text="22%", bg="white").place(x=835, y=150)

root.mainloop()