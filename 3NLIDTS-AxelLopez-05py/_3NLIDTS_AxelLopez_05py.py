import tkinter as tk
from tkinter import messagebox
import re

# Funciones de Validación y Utilidad

def limpiar_campos():
    entry_nombres.delete(0, tk.END)
    entry_apellidos.delete(0, tk.END)
    entry_edad.delete(0, tk.END)
    entry_estatura.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    var_genero.set(0)

def es_entero_valido(valor):
    try:
        int(valor)
        return True
    except ValueError:
        return False

def es_decimal_valido(valor):
    try:
        float(valor)
        return True
    except ValueError:
        return False

def es_entero_valido_de_10_digitos(valor):
    return valor.isdigit() and len(valor) == 10

def es_texto_valido(valor):
    # El patrón regex '^[a-zA-Z\s]+$' es más robusto para texto con espacios.
    return bool(re.match("^[a-zA-Z\s]+$", valor))


def guardar_datos():
    # 1. Obtener los datos de los campos
    nombres = entry_nombres.get()
    apellidos = entry_apellidos.get()
    edad = entry_edad.get()
    estatura = entry_estatura.get()
    telefono = entry_telefono.get()
    genero = ""

    # 2. Obtener el género seleccionado
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"
    # Añadimos unimport tkinter as tk

# Funciones de Validacion y Utilidad

def limpiar_campos():
    entry_nombres.delete(0, tk.END)
    entry_apellidos.delete(0, tk.END)
    entry_edad.delete(0, tk.END)
    entry_estatura.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    var_genero.set(0)  # Resetea la variable del Radiobutton

def es_entero_valido(valor):
    try:
        int(valor)
        return True
    except ValueError:
        return False

def es_decimal_valido(valor):
    try:
        float(valor)
        return True
    except ValueError:
        return False

def es_entero_valido_de_10_digitos(valor):
    return valor.isdigit() and len(valor) == 10

def es_texto_valido(valor):
    # El patron regex '^[\sa-zA-Z\s]+$' es mas robusto para texto con espacios.
    return bool(re.match("^[a-zA-Z\s]+$", valor))

def guardar_datos():
    # 1. Obtener los datos de los campos
    nombres = entry_nombres.get()
    apellidos = entry_apellidos.get()
    edad = entry_edad.get()
    estatura = entry_estatura.get()
    telefono = entry_telefono.get()
    genero = ""

    # 2. Obtener el genero seleccionado
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"
    else:
        # Si no se selecciona ningun genero, mostrar un mensaje de advertencia
        messagebox.showerror("Error", "Por favor, seleccione un genero (Hombre o Mujer).")
        return  # Termina la funcion para que no se procese el guardado

    # 3. Validar que los campos tengan el formato correcto
    if (es_entero_valido(edad) and
        es_decimal_valido(estatura) and
        es_entero_valido_de_10_digitos(telefono) and
        es_texto_valido(nombres) and
        es_texto_valido(apellidos)):

        # 4. Crear una cadena con los datos
        datos = f"Nombres: {nombres}\nApellidos: {apellidos}\nEdad: {edad} anos\nEstatura: {estatura} cm\nTelefono: {telefono}\nGenero: {genero}"

        # 5. Guardar los datos en un archivo de texto con codificacion UTF-8
        try:
            with open("datos.txt", "a", encoding="utf-8") as archivo:
                archivo.write(datos + "\n\n")  # Doble salto de linea para separar registros

            # 6. Mostrar un mensaje con los datos capturados
            messagebox.showinfo("Informacion", "Datos guardados con exito!\n\n" + datos)

            # 7. Limpiar los controles despues de guardar
            limpiar_campos()

        except Exception as e:
            messagebox.showerror("Error de Archivo", f"No se pudieron guardar los datos: {e}")

    else:
        # Mostrar mensaje de error si la validacion falla
        messagebox.showerror("Error", "Por favor, ingrese datos validos en todos los campos (Edad: entero, Estatura: decimal, Telefono: 10 digitos, Nombres/Apellidos: solo texto, Genero: seleccionado).")

ventana = tk.Tk()
ventana.title("Formulario de Registro")

var_genero = tk.IntVar()


label_nombres = tk.Label(ventana, text="Nombres:")
label_nombres.pack()
entry_nombres = tk.Entry(ventana)
entry_nombres.pack()

label_apellidos = tk.Label(ventana, text="Apellidos:")
label_apellidos.pack()
entry_apellidos = tk.Entry(ventana)
entry_apellidos.pack()

label_edad = tk.Label(ventana, text="Edad:")
label_edad.pack()
entry_edad = tk.Entry(ventana)
entry_edad.pack()

label_estatura = tk.Label(ventana, text="Estatura (cm):")
label_estatura.pack()
entry_estatura = tk.Entry(ventana)
entry_estatura.pack()

label_telefono = tk.Label(ventana, text="Telefono:")
label_telefono.pack()
entry_telefono = tk.Entry(ventana)
entry_telefono.pack()

label_genero = tk.Label(ventana, text="Genero:")
label_genero.pack()

rb_hombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1)
rb_hombre.pack()
rb_mujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2)
rb_mujer.pack()

btn_guardar = tk.Button(ventana, text="Guardar", command=guardar_datos)
btn_guardar.pack()

btn_borrar = tk.Button(ventana, text="Borrar Campos", command=limpiar_campos)
btn_borrar.pack()

ventana.mainloop()

