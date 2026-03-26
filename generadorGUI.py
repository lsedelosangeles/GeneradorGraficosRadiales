import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog, messagebox

def generar_radares(ruta_csv):
    try:
        # 1. Carga y limpieza de datos
        df = pd.read_csv(ruta_csv)
        parametros = df.iloc[:, 0].tolist()
        miembros = list(df.columns[1:])
        datos = df.iloc[:, 1:].apply(pd.to_numeric, errors='coerce').fillna(0)

        # 2. Configuración de ángulos
        N = len(parametros)
        angulos = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
        angulos += angulos[:1] # Cerrar el círculo

        # Escala global
        valor_min = 0
        valor_max = datos.max().max()

        for miembro in miembros:
            valores = datos[miembro].tolist()
            valores += valores[:1] # Cerrar los datos
            
            fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
            
            # Dibujar datos
            ax.plot(angulos, valores, color='teal', linewidth=2, linestyle='solid')
            ax.fill(angulos, valores, color='teal', alpha=0.25)
            
            # Etiquetas
            plt.xticks(angulos[:-1], parametros)
            ax.set_ylim(valor_min, valor_max * 1.1)
            plt.title(f"Perfil: {miembro}", size=14, color='darkslategrey')
            
            # Guardado automático
            plt.savefig(f"radar_{miembro}.png", dpi=100)
            plt.close()

        messagebox.showinfo("Éxito", f"Se han generado {len(miembros)} gráficos en la carpeta del script.")
        
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo procesar el archivo:\n{e}")

def seleccionar_archivo():
    # Abrir ventana de selección
    ruta = filedialog.askopenfilename(
        title="Seleccionar archivo CSV",
        filetypes=(("Archivos CSV", "*.csv"), ("Todos los archivos", "*.*"))
    )
    
    if ruta:
        lbl_archivo.config(text=f"Archivo: {ruta.split('/')[-1]}")
        btn_procesar.config(state="normal", command=lambda: generar_radares(ruta))

# --- Configuración de la Ventana Principal ---
root = tk.Tk()
root.title("Generador de Perfiles")
root.geometry("400x250")
root.resizable(False, False)

# Elementos visuales
tk.Label(root, text="Generador de Gráficos Radiales", font=("Arial", 14, "bold"), pady=10).pack()

btn_seleccionar = tk.Button(root, text="1. Seleccionar CSV", command=seleccionar_archivo, width=20)
btn_seleccionar.pack(pady=10)

lbl_archivo = tk.Label(root, text="Ningún archivo seleccionado", fg="grey")
lbl_archivo.pack()

btn_procesar = tk.Button(root, text="2. Generar Gráficos", state="disabled", width=20, bg="green", fg="white")
btn_procesar.pack(pady=20)

root.mainloop()