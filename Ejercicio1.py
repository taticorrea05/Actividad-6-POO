
import tkinter as tk
from tkinter import messagebox


class Contacto:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono


class ArchivoContactos:
    def __init__(self):
        self.archivo = "contactos.txt"

        with open(self.archivo, "a", encoding="utf-8"):
            pass

    def leer(self):
        contactos = []

        with open(self.archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                if linea.strip():
                    nombre, telefono = linea.strip().split(";")
                    contactos.append(Contacto(nombre, telefono))

        return contactos

    def guardar(self, contactos):
        with open(self.archivo, "w", encoding="utf-8") as archivo:
            for contacto in contactos:
                archivo.write(contacto.nombre + ";" +
                              contacto.telefono + "\n")

    def crear(self, nombre, telefono):
        contactos = self.leer()

        for contacto in contactos:
            if contacto.nombre.lower() == nombre.lower():
                return False

        contactos.append(Contacto(nombre, telefono))
        self.guardar(contactos)
        return True

    def actualizar(self, nombre, telefono):
        contactos = self.leer()

        for contacto in contactos:
            if contacto.nombre.lower() == nombre.lower():
                contacto.telefono = telefono
                self.guardar(contactos)
                return True

        return False

    def eliminar(self, nombre):
        contactos = self.leer()

        for contacto in contactos:
            if contacto.nombre.lower() == nombre.lower():
                contactos.remove(contacto)
                self.guardar(contactos)
                return True

        return False


class AgendaContactos:
    def __init__(self, ventana):
        self.ventana = ventana
        self.archivo = ArchivoContactos()

        ventana.title("Agenda de contactos")
        ventana.geometry("500x450")

        tk.Label(
            ventana,
            text="Agenda de contactos",
            font=("Arial", 18, "bold")
        ).pack(pady=15)

        tk.Label(ventana, text="Nombre:").pack()

        self.nombre = tk.Entry(ventana, width=35)
        self.nombre.pack(pady=5)

        tk.Label(ventana, text="Teléfono:").pack()

        self.telefono = tk.Entry(ventana, width=35)
        self.telefono.pack(pady=5)

        botones = tk.Frame(ventana)
        botones.pack(pady=15)

        tk.Button(
            botones, text="Create", width=10,
            command=self.crear
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            botones, text="Read", width=10,
            command=self.leer
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            botones, text="Update", width=10,
            command=self.actualizar
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            botones, text="Delete", width=10,
            command=self.eliminar
        ).grid(row=0, column=3, padx=5)

        self.resultado = tk.Text(
            ventana, width=50, height=10
        )
        self.resultado.pack(pady=10)

        self.leer()

    def validar(self):
        nombre = self.nombre.get().strip()
        telefono = self.telefono.get().strip()

        if not nombre or not telefono:
            messagebox.showwarning(
                "Aviso", "Complete todos los campos."
            )
            return False

        if ";" in nombre or not telefono.isdigit():
            messagebox.showwarning(
                "Aviso", "Ingrese datos válidos."
            )
            return False

        return True

    def limpiar(self):
        self.nombre.delete(0, tk.END)
        self.telefono.delete(0, tk.END)

    # Punto 1: Create
    def crear(self):
        if not self.validar():
            return

        nombre = self.nombre.get().strip()
        telefono = self.telefono.get().strip()

        if self.archivo.crear(nombre, telefono):
            messagebox.showinfo(
                "Create", "Contacto creado correctamente."
            )
            self.limpiar()
            self.leer()
        else:
            messagebox.showwarning(
                "Aviso", "El contacto ya existe."
            )

    # Punto 2: Read
    def leer(self):
        self.resultado.config(state="normal")
        self.resultado.delete("1.0", tk.END)

        contactos = self.archivo.leer()

        self.resultado.insert(
            tk.END, "CONTACTOS REGISTRADOS\n\n"
        )

        if not contactos:
            self.resultado.insert(
                tk.END, "No hay contactos registrados."
            )

        for contacto in contactos:
            self.resultado.insert(
                tk.END,
                contacto.nombre + " - " +
                contacto.telefono + "\n"
            )

        self.resultado.config(state="disabled")

    # Punto 3: Update
    def actualizar(self):
        if not self.validar():
            return

        nombre = self.nombre.get().strip()
        telefono = self.telefono.get().strip()

        if self.archivo.actualizar(nombre, telefono):
            messagebox.showinfo(
                "Update", "Contacto actualizado correctamente."
            )
            self.limpiar()
            self.leer()
        else:
            messagebox.showwarning(
                "Aviso", "El contacto no existe."
            )

    # Punto 4: Delete
    def eliminar(self):
        nombre = self.nombre.get().strip()

        if not nombre:
            messagebox.showwarning(
                "Aviso", "Ingrese el nombre del contacto."
            )
            return

        confirmar = messagebox.askyesno(
            "Delete", "¿Desea eliminar este contacto?"
        )

        if confirmar:
            if self.archivo.eliminar(nombre):
                messagebox.showinfo(
                    "Delete", "Contacto eliminado correctamente."
                )
                self.limpiar()
                self.leer()
            else:
                messagebox.showwarning(
                    "Aviso", "El contacto no existe."
                )


if __name__ == "__main__":
    ventana = tk.Tk()
    aplicacion = AgendaContactos(ventana)
    ventana.mainloop()
