# Resultados y Estadísticas – Lab 4.3 Geoprocesamiento (`Lab05_3`)

## 1. Archivos Generados en `Salida/`

| Herramienta ArcToolbox | Archivo Generado | Formatos | Resolución | Rango de Valores |
| :--- | :--- | :---: | :---: | :---: |
| `Polygon to Raster` | `Salida/scz_pobla` | GRID y GeoTIFF (`.tif`) | `30 x 30 m` | `0` a `6` (`730 x 872` px) |
| `Reclassify` | `Salida/scz_pobla_r` | GRID y GeoTIFF (`.tif`) | `30 x 30 m` | `1`, `2`, `3`, `4` (0 a NoData) |
| `Extract by Mask` | `Salida/corte_pobla_r` | GRID y GeoTIFF (`.tif`) | `30 x 30 m` | `1`, `2`, `3`, `4` (`477 x 781` px) |
| `Raster Attribute Table (VAT)` | `Salida/corte_pobla_r.vat.dbf` | DBF | — | Campo `ETIQUETA` poblado |

---

## 2. Cuadro Resumen de Densidad Poblacional (`corte_pobla_r`)

| Valor (`VALUE`) | Etiqueta Asignada (`ETIQUETA`) | Celdas (`COUNT`) | Superficie (`m²`) | Superficie (`ha`) | Porcentaje |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **`1`** | **`Densidad Baja`** | `29424` | `26481600.00` | `2648.16` | `51.35%` |
| **`2`** | **`Densidad Media`** | `22825` | `20542500.00` | `2054.25` | `39.83%` |
| **`3`** | **`Densidad Media Alta`** | `4072` | `3664800.00` | `366.48` | `7.11%` |
| **`4`** | **`Densidad Alta`** | `978` | `880200.00` | `88.02` | `1.71%` |
| **Total** | — | **`57299`** | **`51569100.00`** | **`5156.91`** | **`100.00%`** |

---

## 3. Desglose del Ráster Base Metropolitano (`scz_pobla`)

| Densidad Original | Celdas (`COUNT`) | Superficie (`ha`) | Reclasificación en `scz_pobla_r` |
| :---: | :---: | :---: | :---: |
| `0` | `295373` | `26583.57` | `NoData` (Áreas no pobladas) |
| `1` | `19002` | `1710.18` | Clase `1` |
| `2` | `11830` | `1064.70` | Clase `1` |
| `3` | `18278` | `1645.02` | Clase `2` |
| `4` | `4547` | `409.23` | Clase `2` |
| `5` | `4072` | `366.48` | Clase `3` |
| `6` | `978` | `88.02` | Clase `4` |
