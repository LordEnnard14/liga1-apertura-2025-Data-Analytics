#Este archivo se analizan las estadísticas del dataset creado

import pandas as pd

#Cargamos el csv

ARCHIVO = "liga1_apertura_2025.csv"

df = pd.read_csv(ARCHIVO, encoding="utf-8-sig")
df_validos = df[df["goles_local"].notna()].copy()

print("="*50)
print(" Estadísticas - Torneo apertura 2025")
print("="*50)

# Estadísticas generales

total_goles = df_validos["goles_local"].sum() + df_validos["goles_visitante"].sum()
promedio_goles = total_goles / len(df_validos)
conteo = df_validos["resultado"].value_counts()

print(f"\nPartidos jugados   : {len(df_validos)}")
print(f"Total goles        : {int(total_goles)}")
print(f"Promedio goles/pdo : {promedio_goles:.2f}")
print(f"\nVictorias local    : {conteo.get('Local', 0)}")
print(f"Victorias visita   : {conteo.get('Visita', 0)}")
print(f"Empates            : {conteo.get('Empate', 0)}")

# Goles como local

print("\n Top 5 equipos más goleadores como local")

top_goles_local = (
    df_validos.groupby("equipo_local")["goles_local"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_goles_local.to_string())


#Goles como visita

print("\nTop 5 equipos más goleadores de visita")
top_goles_visita = (
    df_validos.groupby("equipo_visitante")["goles_visitante"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
    )

print(top_goles_visita.to_string())


#Goles totales por equipo

print("\n Top 5 equipos más goleadores")

goles_como_local = df_validos.groupby("equipo_local")["goles_local"].sum()
goles_como_visitante = df_validos.groupby("equipo_visitante")["goles_visitante"].sum()

goles_totales = (
    pd.concat([goles_como_local.rename("goles"),goles_como_visitante.rename("goles")])
    .groupby(level=0)
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print(goles_totales.to_string())


# Goles por jornada
print("\n--- Goles por jornada ---")
goles_por_fecha = (
    df_validos.assign(goles_partido=df_validos["goles_local"] + df_validos["goles_visitante"])
    .groupby("fecha_numero")["goles_partido"]
    .sum()
)
print(goles_por_fecha.to_string())