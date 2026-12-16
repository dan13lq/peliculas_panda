import pandas as pd

df = pd.read_csv("peliculas.csv")

print("Filas y columnas:", df.shape)
print("Columnas:", df.columns.tolist())
print("Valores nulos:\n", df.isnull().sum())
print(df.head())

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