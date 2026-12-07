# Resultados y Cuadro Resumen – Lab 4.4 Geoprocesamiento (`Lab05_4`)

## 1. Archivos Generados en `Salida/`

| Inciso | Herramienta ArcToolbox | Archivo Generado | Sistema de Coordenadas | Celda | Rango / Valores |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **1** | `Project Raster` | `Salida/dem_scz_UTm20S.tif` | `WGS 1984 UTM Zone 20S` (`32720`) | `30 x 30 m` | `338` a `1167` msnm (`1504 x 1252` px) |
| **2** | `Extract by Mask` | `Salida/corte_dem.tif` | `WGS 1984 UTM Zone 20S` (`32720`) | `30 x 30 m` | `365` a `498` msnm (`633 x 781` px) |
| **3** | `Reclassify` | `Salida/corte_dem_r.tif` | `WGS 1984 UTM Zone 20S` (`32720`) | `30 x 30 m` | Clases enteras `1`, `3`, `5`, `7` |
| **4** | `VAT / Symbology` | `Salida/corte_dem_r.tif.vat.dbf` | — | — | Campo `ETIQUETA` poblado |

---

## 2. Tabla de Atributos Verificada (`corte_dem_r.tif`)

| `VALUE` | `ETIQUETA` (Literal Inciso 4) | `COUNT` (Celdas) | Área (`m²`) | Área (`ha`) | Porcentaje |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **`1`** | `365 a 400 msnm` | `5895` | `5305500.00` | `530.55` | `1.20%` |
| **`3`** | `401 a 440 msnm` | `77380` | `69642000.00` | `6964.20` | `15.76%` |
| **`5`** | `441 a 470 msnm` | `320779` | `288701100.00` | `28870.11` | `65.32%` |
| **`7`** | `471 a 496 msnm` | `87010` | `78309000.00` | `7830.90` | `17.72%` |
| **Total** | — | **`491064`** | **`441957600.00`** | **`44195.76`** | **`100.00%`** |

### Notas Técnicas Relevantes
1. **Nombre `dem_scz_UTm20S.tif`:** Esri GRID limita el nombre a 13 caracteres (`ERROR 000472`), por lo que el formato GeoTIFF (`.tif`) permite mantener exactamente los 14 caracteres solicitados.
2. **Extremos `497` y `498` msnm:** En `corte_dem.tif` (remuestreo `NEAREST`), existen únicamente `2` píxeles en `497` y `498` (`0.0004%` del total). Se incluyeron hasta `498` en la clase superior (`471 - 498 -> 1`) para evitar celdas `NoData` dentro del polígono de estudio.
3. **Etiquetado en Inciso 4:** El enunciado indica `corte_pobla_r` (errata de plantilla para `corte_dem_r`) y lista las etiquetas en orden inverso respecto a la ponderación del Inciso 3 (`365–400 -> 7`). Se aplicaron literalmente las etiquetas solicitadas para `1, 3, 5, 7` y se documentó esta observación en el informe Word.
