# Resultados y Estadísticas – Lab 4.5 Vulnerabilidad Santa Cruz (`Lab05_5`)

## 1. Archivos Generados en `Salida/`

| Herramienta ArcToolbox | Archivo Generado | Formatos | Celdas Evaluadas | Rango de Valores |
| :--- | :--- | :---: | :---: | :---: |
| `Raster Calculator (Map Algebra)` | `Salida/vulne_scz` | GRID y GeoTIFF (`.tif`) | `585` | `3` a `11` |
| `Reclassify` | `Salida/vulnera_r` | GRID y GeoTIFF (`.tif`) | `585` | `1`, `2`, `3` |
| `Raster Attribute Table (VAT)` | `Salida/vulnera_r.vat.dbf` | DBF | `3` filas | Campo `ETIQUETA` poblado |

---

## 2. Cuadro Resumen de Vulnerabilidad por Clase (`vulnera_r`)

| Valor (`VALUE`) | Etiqueta Asignada | Celdas (`COUNT`) | Área (`m²`) | Área (`ha`) | Porcentaje | Grado de Exposición |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **`1`** | **`1 Baja`** | `221` | `198900.00` | `19.89` | `37.78%` | Valores originales `3, 4 y 5` |
| **`2`** | **`2 Media`** | `303` | `272700.00` | `27.27` | `51.79%` | Valores originales `6, 7 y 8` |
| **`3`** | **`3 Alta`** | `61` | `54900.00` | `5.49` | `10.43%` | Valores originales `9, 10 y 11` (Franja ribereña) |
| **Total** | — | **`585`** | **`526500.00`** | **`52.65`** | **`100.00%`** | Mancha urbana vulnerable evaluada |

---

## 3. Desglose Detallado de Suma en `vulne_scz`

| Valor de Suma | Recuento de Celdas | Superficie (`ha`) | Clase Reclasificada |
| :---: | :---: | :---: | :---: |
| `3` | `41` | `3.69` | `1 Baja` |
| `4` | `62` | `5.58` | `1 Baja` |
| `5` | `118` | `10.62` | `1 Baja` |
| `6` | `38` | `3.42` | `2 Media` |
| `7` | `178` | `16.02` | `2 Media` |
| `8` | `87` | `7.83` | `2 Media` |
| `9` | `42` | `3.78` | `3 Alta` |
| `10` | `16` | `1.44` | `3 Alta` |
| `11` | `3` | `0.27` | `3 Alta` |
