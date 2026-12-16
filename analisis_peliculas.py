import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("peliculas.csv")

#print("Filas y columnas:", df.shape)
#print("Columnas:", df.columns.tolist())
#print("Valores nulos:\n", df.isnull().sum())
#print(df.head())

df_transformado = df[["titulo", "genero", "calificacion"]].copy()
df_transformado["clasica"] = df["anio"] < 1995

def clasificar_apreciacion(calificacion):
    if calificacion > 8.5:
        return "Excelente"
    elif 7.0 <= calificacion <= 8.5:
        return "Buena"
    elif 5.0 <= calificacion < 7.0:
        return "Regular"
    elif 3.0 <= calificacion < 5.0:
        return "Mala"
    elif 0.0 <= calificacion < 3.0:
        return "Pésima"
    return "Sin clasificar"


df_transformado["Apreciacion"] = df_transformado["calificacion"].apply(
    clasificar_apreciacion
)

df_transformado.to_csv("peliculas_transformadas.csv", index=False)
print("CSV exportado correctamente.")
print(df_transformado.head())

top5_generos = df["genero"].value_counts().head(5).index

cantidad_top5 = df["genero"].value_counts().head(5).sort_values(ascending=True)
promedio_top5 = (
    df[df["genero"].isin(top5_generos)]
    .groupby("genero")["calificacion"]
    .mean()
    .sort_values(ascending=True)
)

# Gráfica 1: Promedio de calificación por género (Top 5)
plt.figure(figsize=(8.5, 4.5))
promedio_top5.plot(kind="barh", color="#4C72B0")
plt.title("Promedio de calificación por género (Top 5)")
plt.xlabel("Calificación promedio")
plt.ylabel("Género")
plt.xlim(0, 10)
plt.grid(axis="x", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("generosCalificaciones.png", dpi=150)
plt.close()

# Gráfica 2: Cantidad de películas por género (Top 5)
plt.figure(figsize=(8.5, 4.5))
cantidad_top5.plot(kind="barh", color="#55A868")
plt.title("Cantidad de películas por género (Top 5)")
plt.xlabel("Cantidad de películas")
plt.ylabel("Género")
plt.grid(axis="x", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("generosCantidad.png", dpi=150)
plt.close()

print("Gráficas generadas correctamente.")