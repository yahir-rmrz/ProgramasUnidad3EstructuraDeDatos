
from tkinter import *
from tkinter import messagebox

# -------------------- Clase de validaciones --------------------
class validar:
    def ValidarNumeros(self, valor):
        return valor.isdigit()

    def ValidarLetras(self, valor):
        return valor.replace(" ", "").isalpha()

    def ValidarEntradas(self, valor):
        return len(valor) == 2  # solo dos digitos permitidos en algunos casos


# -------------------- Clase principal --------------------
class AppPrincipal:
    def __init__(self):
        self.val = validar()
        self.ventana = Tk()
        self.ventana.title("Aplicacion Unificada U3")
        ancho, alto = 550, 450
        x = (self.ventana.winfo_screenwidth()//2) - (ancho//2)
        y = (self.ventana.winfo_screenheight()//2) - (alto//2)
        self.ventana.geometry(f"{ancho}x{alto}+{x}+{y}")
        self.ventana.resizable(False, False)

        self.lis = []
        self.crear_interfaz()
        self.ventana.mainloop()

    # -------------------- Interfaz --------------------
    def crear_interfaz(self):
        Label(self.ventana, text="Registro General", font=("Arial", 12, "bold")).place(x=200, y=10)

        # Placeholders
        self.place_nombre = "Nombre"
        self.place_apaterno = "Apellido Paterno"
        self.place_amaterno = "Apellido Materno"
        self.place_tel = "Telefono (10 digitos)"
        self.place_dom = "Domicilio"
        self.place_dia = "Dia"
        self.place_mes = "Mes"
        self.place_anio = "Anio"

        # Entradas
        self.nombre = self.crear_entry(20, 50, self.place_nombre)
        self.apaterno = self.crear_entry(180, 50, self.place_apaterno)
        self.amaterno = self.crear_entry(340, 50, self.place_amaterno)
        self.telefono = self.crear_entry(20, 90, self.place_tel)
        self.domicilio = self.crear_entry(250, 90, self.place_dom)
        self.dia = self.crear_entry(20, 130, self.place_dia, w=60)
        self.mes = self.crear_entry(90, 130, self.place_mes, w=60)
        self.anio = self.crear_entry(160, 130, self.place_anio, w=80)

        # Seleccion de sexo
        Label(self.ventana, text="Sexo:").place(x=270, y=130)
        self.sexo = StringVar(value="F")
        Radiobutton(self.ventana, text="F", variable=self.sexo, value="F").place(x=310, y=130)
        Radiobutton(self.ventana, text="M", variable=self.sexo, value="M").place(x=340, y=130)

        # Lista
        self.lista = Listbox(self.ventana, height=12, width=70, bg="lightgray", activestyle="dotbox", fg="black")
        self.lista.place(x=20, y=200)

        # Botones
        Button(self.ventana, text="Agregar", command=self.agregar).place(x=20, y=165, width=70)
        Button(self.ventana, text="Eliminar", command=self.eliminar).place(x=100, y=165, width=70)
        Button(self.ventana, text="Ordenar Up", command=lambda: self.ordenar(True)).place(x=180, y=165, width=70)
        Button(self.ventana, text="Ordenar Down", command=lambda: self.ordenar(False)).place(x=260, y=165, width=70)

        # Modo pila/cola
        self.modo = StringVar(value="Pilas")
        Radiobutton(self.ventana, text="Pilas", variable=self.modo, value="Pilas").place(x=360, y=165)
        Radiobutton(self.ventana, text="Colas", variable=self.modo, value="Colas").place(x=420, y=165)

    # -------------------- Crear entradas con placeholder --------------------
    def crear_entry(self, x, y, texto, w=140):
        e = Entry(self.ventana, fg="gray")
        e.insert(0, texto)
        e.place(x=x, y=y, width=w)
        e.bind("<FocusIn>", lambda event, ent=e, t=texto: self.quitar_placeholder(event, ent, t))
        e.bind("<FocusOut>", lambda event, ent=e, t=texto: self.poner_placeholder(event, ent, t))
        return e

    def quitar_placeholder(self, event, entry, texto):
        if entry.get() == texto:
            entry.delete(0, END)
            entry.config(fg="black")

    def poner_placeholder(self, event, entry, texto):
        if entry.get() == "":
            entry.insert(0, texto)
            entry.config(fg="gray")

    # -------------------- Agregar datos --------------------
    def agregar(self):
        nombre = self.nombre.get()
        ap = self.apaterno.get()
        am = self.amaterno.get()
        tel = self.telefono.get()
        dom = self.domicilio.get()
        dia = self.dia.get()
        mes = self.mes.get()
        anio = self.anio.get()

        # Validaciones basicas
        if "" in (nombre, ap, am, tel, dom, dia, mes, anio) or \
           any(x in (self.place_nombre, self.place_apaterno, self.place_amaterno,
                     self.place_tel, self.place_dom, self.place_dia,
                     self.place_mes, self.place_anio)
               for x in (nombre, ap, am, tel, dom, dia, mes, anio)):
            messagebox.showerror("Error", "Faltan datos por llenar.")
            return

        if not self.val.ValidarLetras(nombre) or not self.val.ValidarLetras(ap) or not self.val.ValidarLetras(am):
            messagebox.showerror("Error", "Los nombres deben contener solo letras.")
            return

        if not self.val.ValidarNumeros(tel) or len(tel) != 10:
            messagebox.showerror("Error", "El telefono debe tener 10 digitos numericos.")
            return

        if not (self.val.ValidarNumeros(dia) and self.val.ValidarNumeros(mes) and self.val.ValidarNumeros(anio)):
            messagebox.showerror("Error", "La fecha debe ser numerica.")
            return

        if int(dia) > 31 or int(mes) > 12:
            messagebox.showerror("Error", "Fecha invalida.")
            return

        # RFC simplificado
        rfc = f"{ap[0:2]}{am[0]}{nombre[0]}{anio[-2:]}{mes.zfill(2)}{dia.zfill(2)}".upper()

        # Clave personalizada (del Prog3)
        clave = nombre[0].upper() + tel[0] + dom[2:].upper()

        # Sexo
        sexo = "Femenino" if self.sexo.get() == "F" else "Masculino"

        # Concatenar todo
        persona = f"{clave} | {rfc} | {nombre} {ap} {am} | {tel} | {dom} | {sexo}"
        self.lista.insert(END, persona)

        # Limpiar
        for e, t in [(self.nombre, self.place_nombre), (self.apaterno, self.place_apaterno),
                     (self.amaterno, self.place_amaterno), (self.telefono, self.place_tel),
                     (self.domicilio, self.place_dom), (self.dia, self.place_dia),
                     (self.mes, self.place_mes), (self.anio, self.place_anio)]:
            e.delete(0, END)
            e.insert(0, t)
            e.config(fg="gray")

    # -------------------- Eliminar (pilas/colas) --------------------
    def eliminar(self):
        if self.lista.size() <= 0:
            messagebox.showerror("Error", "La lista esta vacia.")
            return
        if self.modo.get() == "Pilas":
            self.lista.delete(self.lista.size() - 1)
        else:
            self.lista.delete(0)

    # -------------------- Ordenar lista --------------------
    def ordenar(self, ascendente=True):
        items = list(self.lista.get(0, END))
        if len(items) <= 1:
            return
        items.sort(reverse=not ascendente)
        self.lista.delete(0, END)
        for i in items:
            self.lista.insert(END, i)


# -------------------- Ejecucion principal --------------------
if __name__ == "__main__":
    AppPrincipal()
