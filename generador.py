import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Carga de datos
archivo_csv = "datos.csv"
df = pd.read_csv(archivo_csv)

parametros = df.iloc[:, 0].tolist()
miembros = list(df.columns[1:])
datos = df.iloc[:, 1:].apply(pd.to_numeric, errors='coerce').fillna(0) # Rellenar nulos con 0

# 2. Configuración de ángulos
N = len(parametros)
# Calculamos los ángulos base
angulos = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()

# CERRAMOS el círculo: repetimos el primer ángulo y el primer parámetro (opcional para etiquetas)
angulos_grafico = angulos + [angulos[0]]

# 3. Escala global
valor_min = 0 #datos.min().min()
valor_max = datos.max().max()
# Pequeño margen para que la línea no toque el borde exacto
margin = (valor_max - valor_min) * 0.1
limit_max = valor_max + margin

for miembro in miembros:
    valores = datos[miembro].tolist()
    # CERRAMOS los valores: repetimos el primero
    valores_grafico = valores + [valores[0]]
    
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    
    # Dibujar etiquetas de los ejes (parámetros)
    plt.xticks(angulos, parametros, fontsize=10)
    
    # Dibujar la línea y el relleno
    # Usamos 'angulos_grafico' y 'valores_grafico' que ya tienen el punto de cierre
    ax.plot(angulos_grafico, valores_grafico, color='red', linewidth=2, linestyle='-', zorder=5)
    ax.fill(angulos_grafico, valores_grafico, color='red', alpha=0.25)
    
    # Configurar escala radial
    ax.set_ylim(valor_min, limit_max)
    ax.set_rlabel_position(0)
    
    plt.title(miembro, size=15, color='blue', y=1.1)
    
    # Guardar
    nombre_archivo = f"radar_{miembro}.png"
    plt.savefig(nombre_archivo, dpi=300, bbox_inches='tight')
    plt.close()

print("¡Gráficos generados con éxito!")