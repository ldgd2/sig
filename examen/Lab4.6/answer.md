# Respuestas Oficiales – Lab 4.6 Edición y Geoprocesamiento (`prac01`)

Valores verificados con ArcPy (`WGS 1984 UTM Zone 20S`, EPSG: `32720`), listos para copiar y pegar.

---

## Cuadro Resumen de Respuestas

| Inciso | Pregunta | Respuesta Exacta | Valor Numérico Limpio | Rango de Tolerancia ($\pm 0.01$) | Unidad |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **a)** | **Vía más corta (Punto 1 $\rightarrow$ Punto 2)** | **Vía D** | **`2208.46`** | `2208.45` – `2208.47` | Metros |
| **b)** | **Vía más rápida (Punto 1 $\rightarrow$ Punto 2)** | **Vía B** | **`3.39`** | `3.38` – `3.40` | Minutos |

---

## 1. Tabla Comparativa de Distancias (Inciso a)

| Vía | N° de Tramos | Distancia Exacta (`m`) | Distancia Redondeada (`m`) | Distancia (`km`) | Posición |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **D** | `4` | `2208.4566` | **`2208.46`** | `2.21` | **1.° — Más corta** |
| **B** | `8` | `2307.5905` | `2307.59` | `2.31` | 2.° (`+99.13 m`) |
| **C** | `4` | `2329.7747` | `2329.77` | `2.33` | 3.° (`+121.32 m`) |
| **A** | `9` | `2523.6665` | `2523.67` | `2.52` | 4.° (`+315.21 m`) |

---

## 2. Tabla Comparativa de Tiempos por Revestimiento (Inciso b)

Fórmula aplicada por tramo:
$$t\text{ (min)} = \frac{d\text{ (m)} / 1000}{v\text{ (km/h)}} \times 60$$

| Vía | Asfalto (`60 km/h`) | Loseta (`40 km/h`) | Ripio (`20 km/h`) | Tiempo Exacto (`h`) | Tiempo Exacto (`min`) | Tiempo Redondeado (`min`) | Posición |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **B** | `945.39 m` (`0.9454 min`) | `1095.34 m` (`1.6430 min`) | `266.86 m` (`0.8006 min`) | `0.056484` | `3.3890` | **`3.39`** | **1.° — Más rápida** |
| **D** | `1220.12 m` (`1.2201 min`) | `475.76 m` (`0.7136 min`) | `512.58 m` (`1.5377 min`) | `0.057858` | `3.4715` | `3.47` | 2.° (`+0.08 min`) |
| **C** | `1051.84 m` (`1.0518 min`) | `0.00 m` (`0.0000 min`) | `1277.94 m` (`3.8338 min`) | `0.081428` | `4.8856` | `4.89` | 3.° (`+1.50 min`) |
| **A** | `692.36 m` (`0.6924 min`) | `538.03 m` (`0.8070 min`) | `1293.28 m` (`3.8799 min`) | `0.089654` | `5.3793` | `5.38` | 4.° (`+1.99 min`) |

### Conclusión Analítica
La **Vía D** es la más corta (`2208.46 m`), pero la **Vía B** es la más rápida (`3.39 min` $\approx$ `3 min 23 s`) debido a que reduce a casi la mitad el tramo lento de ripio (`266.86 m` frente a `512.58 m` en la Vía D).
