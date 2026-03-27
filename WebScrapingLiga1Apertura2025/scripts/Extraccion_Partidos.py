"""
Proyecto de Web Scraping sobre partidos de la Liga 1 Perú 2025 | Torneo Apertura
Fuente: https://blog.meridianbet.pe/noticias-de-futbol/liga-1/fixture-liga-1-peru-2025-torneo-apertura/

Librerías necesarias a instalar:
    pip install requests beautifulsoup4 pandas
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

# ── 1. CONFIGURACIÓN ──────────────────────────────────────────────────────────

URL = "https://blog.meridianbet.pe/noticias-de-futbol/liga-1/fixture-liga-1-peru-2025-torneo-apertura"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

ARCHIVO_SALIDA = "liga1_apertura_2025.csv"

# ── 2. PETICIÓN HTTP ──────────────────────────────────────────────────────────

print("Descargando la página...")
response = requests.get(URL, headers=HEADERS, timeout=15)
response.raise_for_status() #Indica si hubo exito en la extracción del HTML
print(f"Página descargada con éxito (status {response.status_code})")

# ── 3. PARSEO CON BEAUTIFULSOUP ───────────────────────────────────────────────

soup = BeautifulSoup(response.text, "html.parser")

# ── 4. EXTRACCIÓN DE DATOS ────────────────────────────────────────────────────

partidos = []

encabezados_fecha = soup.select("h4.acordeon-header")

print(f"Se encontraron {len(encabezados_fecha)} jornadas")

for encabezado in encabezados_fecha:
    jornada_texto = encabezado.get_text(strip=True)
    match = re.search(r"Fecha\s+(\d+)", jornada_texto, re.IGNORECASE)
    numero_fecha = int(match.group(1)) if match else None

    hermano = encabezado.find_next_sibling()

    while hermano:
        if hermano.name == "h4":
            break

        divs_partido = hermano.select("div.partido") if hermano.name else []

        for div in divs_partido:
            texto_completo = div.get_text(" ", strip=True)

            patron = re.search(
                r"^(.+?)\s+vs\s+(.+?)\s+(\d+)\s*[–\-]\s*(\d+)",
                texto_completo,
                re.IGNORECASE
            )

            if patron:
                equipo_local = patron.group(1).strip()
                equipo_visita = patron.group(2).strip()
                goles_local = int(patron.group(3))
                goles_visita = int(patron.group(4))
            
            else:
                equipo_local = texto_completo
                equipo_visita = None
                goles_local = None
                goles_visita = None
            
            if goles_local is not None and goles_visita is not None:
                if goles_local > goles_visita:
                    resultado = "Local"
                elif goles_local < goles_visita:
                    resultado = "Visita"
                else:
                    resultado = "Empate"
            
            else:
                resultado = "Sin resultado"
            
            partidos.append({
                "fecha_numero": numero_fecha,
                "jornada": jornada_texto,
                "equipo_local": equipo_local,
                "equipo_visitante": equipo_visita,
                "goles_local": goles_local,
                "goles_visitante": goles_visita,
                "resultado": resultado,
                "torneo": "Apertura 2025"
            })

        hermano = hermano.find_next_sibling()

# Construcción del dataframe

df = pd.DataFrame(partidos)
df = df.sort_values("fecha_numero").reset_index(drop=True)

df.to_csv(ARCHIVO_SALIDA, index=False, encoding="utf-8-sig")

print(f"Total de partidos extraídos: {len(df)}")
print(f"Dataset guardado en: {ARCHIVO_SALIDA}")