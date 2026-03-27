# 🏆 Análisis Liga 1 Perú 2025 — Torneo Apertura

Proyecto de Web Scraping y visualización de datos sobre los resultados
del Torneo Apertura 2025 de la Liga 1 Perú.

![Dashboard](images/dashboard1.png)

---

## 🛠️ Herramientas utilizadas

- **Python** — Extracción y limpieza de datos
  - `requests` — Peticiones HTTP
  - `BeautifulSoup` — Parseo del HTML
  - `pandas` — Manipulación del dataset
- **Power BI** — Visualización y dashboard

---

## 📁 Estructura del proyecto
```
liga1-apertura-2025/
├── data/              → Dataset en CSV
├── scripts/           → Scripts de Python
├── powerbi/           → Archivo .pbix
├── images/            → Capturas del dashboard
└── README.md
```

---

## ⚙️ Cómo ejecutar los scripts

1. Instala las dependencias:
```bash
pip install requests beautifulsoup4 pandas
```

2. Ejecuta el scraping (genera el CSV):
```bash
python scripts/Extraccion_Partidos.py
```

3. Ejecuta las estadísticas:
```bash
python scripts/Análisis_Dataset.py
```

---

## 📊 ¿Qué muestra el dashboard?

- Total de partidos, goles y promedio por partido
- Goles por jornada a lo largo del torneo
- Distribución de resultados (local, visita, empate)
- Evolución del promedio de goles por jornada
- Equipos más goleadores como local y visitante
- Partidos con más goles del torneo

---

## 📌 Fuente de datos

Los datos obtenidos son de la siguiente fuente pública [Meridianbet Blog](https://blog.meridianbet.pe/noticias-de-futbol/liga-1/fixture-liga-1-peru-2025-torneo-apertura/)
con fines exclusivamente educativos y de aprendizaje.

---

## 👤 Autor

Tu Nombre — [LinkedIn](https://www.linkedin.com/in/andreschurampi14/) · [GitHub](https://github.com/LordEnnard14)