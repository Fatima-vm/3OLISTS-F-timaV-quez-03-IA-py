import tkinter as tk
from tkinter import ttk, messagebox


def convertir_desde_celsius(celsius):
    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15
    return fahrenheit, kelvin


def convertir_desde_fahrenheit(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    kelvin = celsius + 273.15
    return celsius, kelvin


def convertir_desde_kelvin(kelvin):
    celsius = kelvin - 273.15
    fahrenheit = (celsius * 9/5) + 32
    return celsius, fahrenheit


def calcular_temps():
    c = tbCelsius.get().strip()
    f = tbFahrenheit.get().strip()
    k = tbKelvin.get().strip()

    llenos = sum(bool(x) for x in [c, f, k])

    if llenos == 0:
        messagebox.showwarning("Advertencia", "Debes ingresar un valor en una sola unidad.")
        return
    if llenos > 1:
        messagebox.showerror("Error", "Por favor, ingresa solo un valor (Celsius, Fahrenheit o Kelvin).")
        return

    try:
        if c:
            c = float(c)
            f, k = convertir_desde_celsius(c)
            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, f"{f:.2f}")
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, f"{k:.2f}")

        elif f:
            f = float(f)
            c, k = convertir_desde_fahrenheit(f)
            tbCelsius.delete(0, tk.END)
            tbCelsius.insert(0, f"{c:.2f}")
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, f"{k:.2f}")

        elif k:
            k = float(k)
            c, f = convertir_desde_kelvin(k)
            tbCelsius.delete(0, tk.END)
            tbCelsius.insert(0, f"{c:.2f}")
            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, f"{f:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Debes ingresar un número válido.")


def limpiar():
    tbCelsius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)


# Ventana principal
ventana = tk.Tk()
ventana.title("🌡️ Conversor de Temperaturas")
ventana.geometry("350x250")
ventana.resizable(False, False)

# Estilo
style = ttk.Style(ventana)
style.theme_use("clam")  # Otros: "default", "alt", "vista"
style.configure("TLabel", font=("Segoe UI", 11))
style.configure("TButton", font=("Segoe UI", 10), padding=5)
style.configure("TEntry", font=("Segoe UI", 11))

# Frame principal
frame = ttk.Frame(ventana, padding=15)
frame.pack(fill="both", expand=True)

# Labels y entradas
labels = ["Celsius (°C):", "Fahrenheit (°F):", "Kelvin (K):"]
entries = []

for i, text in enumerate(labels):
    ttk.Label(frame, text=text).grid(row=i, column=0, padx=10, pady=10, sticky="e")
    entry = ttk.Entry(frame, width=15)
    entry.grid(row=i, column=1, padx=10, pady=10)
    entries.append(entry)

tbCelsius, tbFahrenheit, tbKelvin = entries

# Botones
btn_frame = ttk.Frame(frame)
btn_frame.grid(row=3, column=0, columnspan=2, pady=15)

ttk.Button(btn_frame, text="Calcular", command=calcular_temps).grid(row=0, column=0, padx=5)
ttk.Button(btn_frame, text="Limpiar", command=limpiar).grid(row=0, column=1, padx=5)
ttk.Button(btn_frame, text="Salir", command=ventana.quit).grid(row=0, column=2, padx=5)
ventana.mainloop()

