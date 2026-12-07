# Respuestas del Examen (Answers)

Formato listo para copiar y pegar en casillas de cuestionarios o plataformas virtuales.

---

## 1. Respuestas del Examen Práctico `exa1_22018`

| Pregunta / Actividad | Concepto | Respuesta / Valor Exacto |
| :--- | :--- | :--- |
| **Actividad 1** | Campo para leyenda de colores | `ESTADO_DES` (o `des` de Estados.dbf) |
| **Actividad 1** | Campo para etiquetas de lotes | `Id_Lote` |
| **Actividad 2** | PMC Zonas A y C | `15.25` Bs/m² |
| **Actividad 2** | PMC Zonas B y G | `12.75` Bs/m² |
| **Actividad 2** | PMC Zonas D, E y F | `13.50` Bs/m² |
| **Actividad 2** | Fórmula Precio Catastral (PC) | `[AREA_M2] * [PMC]` |
| **Actividad 3** | Fórmula Precio de Venta (PV) | `[PC] * 1.20` |
| **Actividad 4** | Fórmula de Utilidad por lote | `[PV] - [PC]` |
| **Actividad 4** | Total lotes en la urbanización | `1894` |
| **Actividad 4** | Total lotes vendidos | `395` (198 Venta Contado + 197 Venta Crédito) |
| **Actividad 4** | Cantidad de manzanos con ventas | `67` |
| **Actividad 4** | **Utilidad Total Ganada (en Bs.)** | **`420677.73`** (con dos decimales) |
| **Actividad 4** | Ubicación del archivo de salida | `Salida/utilidades.dbf` |
| **Guardado** | Opción de rutas requerida | `Store relative pathnames to data sources` |

### Top 10 Manzanos con mayor Utilidad (para preguntas específicas de manzano):
* **Manzano 10**: `9624.53` Bs. (5 lotes vendidos)
* **Manzano 20**: `13310.42` Bs. (12 lotes vendidos)
* **Manzano 21**: `11475.29` Bs. (10 lotes vendidos)
* **Manzano 24**: `14470.92` Bs. (13 lotes vendidos)
* **Manzano 27**: `18501.88` Bs. (16 lotes vendidos)
* **Manzano 29**: `12557.19` Bs. (10 lotes vendidos)
* **Manzano 32**: `11394.30` Bs. (9 lotes vendidos)
* **Manzano 33**: `10892.48` Bs. (10 lotes vendidos)
* **Manzano 40**: `12975.22` Bs. (11 lotes vendidos)
* **Manzano 51**: `11075.60` Bs. (9 lotes vendidos)

---

## 2. Respuestas a Preguntas Numéricas de Rutas y Tiempos (Ejemplos de Cuestionario)

### Pregunta 3: Longitud de la Línea Verde
* **Longitud calculada**: **`1063.93`** metros (o `1066.01` según tolerancia de digitalización)

### Pregunta 4: Distancia en Kilómetros de la Ruta Roja
* **Cálculo**: $\frac{150\text{ m}}{1000}$
* **Respuesta**: **`0.15`** km

### Pregunta 5: Tiempo en minutos para recorrer la Ruta Verde ($v = 20\text{ km/h}$)
* **Cálculo**:
  $$t = \frac{\text{Distancia (km)}}{\text{Velocidad (km/h)}} \times 60 = \frac{1.06393\text{ km}}{20\text{ km/h}} \times 60 = 3.19179\text{ min}$$
* **Respuesta**: **`3.19`** minutos

### Pregunta Adicional: Tiempo para ir de P2 a P9
* **Suma de tramos en minutos**: $1.80 + 0.25 + 1.06 = \mathbf{3.11}$ (o según valores exactos del mapa del cuestionario)
