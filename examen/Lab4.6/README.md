# Lab 4.6 - Edición y Geoprocesamiento (`prac01`)

Guía paso a paso para ejecutar y comprobar la práctica en **ArcGIS Desktop 10.8 (ArcMap / ArcToolbox)** y mediante el script reproducible [`script.py`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/examen/Lab4.6/script.py).

---

## 1. Datos de Entrada y Carpeta de Entrega
* **Proyecto ArcMap**: [`prac01.mxd`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/lab4.6/prac01/prac01.mxd) (`WGS_1984_UTM_Zone_20S`, rutas relativas activadas).
* **Capas base**:
  * `puntos.shp`: 2 puntos (`Id = 1` y `Id = 2`).
  * `vias.shp`: 25 tramos agrupados en las vías `A`, `B`, `C` y `D`.
  * `viasxreves.shp`: 25 tramos con atributo `revestimie` (`asfalto`, `loseta`, `ripio`).
* **Carpeta de resultados**: [`prac01/salida/`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/lab4.6/prac01/salida)

---

## 2. Paso a Paso en ArcMap (GUI)

### Inciso a): Vía más corta y distancia en metros
1. Abrir **`prac01.mxd`** en ArcMap y confirmar que el Data Frame esté en **WGS 1984 UTM Zone 20S**.
2. Exportar `vias` a `prac01\salida\vias_dist.shp` (clic derecho en `vias` $\rightarrow$ **Data $\rightarrow$ Export Data**).
3. Abrir la tabla de atributos de `vias_dist` (**Open Attribute Table**):
   * **Table Options $\rightarrow$ Add Field**: `DIST_M` (`Double`) y `DIST_KM` (`Double`).
   * Clic derecho en `DIST_M` $\rightarrow$ **Calculate Geometry** $\rightarrow$ Property: **Length**, Units: **Meters [m]**.
   * Clic derecho en `DIST_KM` $\rightarrow$ **Field Calculator** $\rightarrow$ `[DIST_M] / 1000`.
4. Resumir longitudes por ruta:
   * Clic derecho en el campo `via` $\rightarrow$ **Summarize...** $\rightarrow$ marcar **Sum** para `DIST_M` y `DIST_KM` $\rightarrow$ guardar como `prac01\salida\tabla_distancias.dbf`.
   * *(Opcional cartográfico)* **ArcToolbox $\rightarrow$ Data Management Tools $\rightarrow$ Generalization $\rightarrow$ Dissolve** por campo `via` sumando `DIST_M` $\rightarrow$ `salida\vias_disueltas.shp`, y **Analysis Tools $\rightarrow$ Extract $\rightarrow$ Select** (`"via" = 'D'`) $\rightarrow$ `salida\via_mas_corta.shp`.
5. Al abrir `tabla_distancias.dbf` se verifica que la **Vía D** es la más corta con **`2208.46` m**.

---

### Inciso b): Vía más rápida y tiempo en minutos
1. Exportar `viasxreves` a `prac01\salida\viasxreves_tiemp.shp`.
2. Abrir su tabla de atributos y agregar 5 campos de tipo `Double`: `DIST_M`, `DIST_KM`, `VEL_KMH`, `TIEM_HR`, `TIEM_MIN`.
3. Calcular `DIST_M` con **Calculate Geometry** (Length, Meters) y `DIST_KM` con **Field Calculator** (`[DIST_M] / 1000`).
4. Asignar velocidades por revestimiento usando **Select by Attributes** + **Field Calculator** sobre `VEL_KMH`:
   * `"revestimie" = 'ripio'` $\rightarrow$ `20`
   * `"revestimie" = 'loseta'` $\rightarrow$ `40`
   * `"revestimie" = 'asfalto'` $\rightarrow$ `60`
5. Limpiar selección (**Clear Selected Features**) y calcular los tiempos con **Field Calculator**:
   * `TIEM_HR` = `[DIST_KM] / [VEL_KMH]`
   * `TIEM_MIN` = `[TIEM_HR] * 60`
6. Resumir por ruta: clic derecho en `via` $\rightarrow$ **Summarize...** $\rightarrow$ sumar `DIST_M`, `DIST_KM`, `TIEM_HR` y `TIEM_MIN` $\rightarrow$ guardar como `prac01\salida\tabla_tiempos.dbf`.
7. Generar `salida\vias_tiempo_total.shp` (**Dissolve**) y `salida\via_mas_rapida.shp` (**Select**: `"via" = 'B'`).
8. En `tabla_tiempos.dbf` se confirma que la **Vía B** es la más rápida con **`3.39` minutos**.

---

### Rutas Relativas y Empaquetado
1. Ir al menú **File $\rightarrow$ Map Document Properties...**
2. Marcar **[x] Store relative pathnames to data sources** y guardar el proyecto (**File $\rightarrow$ Save**).
3. Comprimir la carpeta `prac01` en [`prac01.zip`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/lab4.6/prac01.zip) excluyendo cualquier archivo temporal `*.lock`.

---

## 3. Entregables Generados
* **Documento Word**: [`Informe_Lab4.6_Edicion_Geoprocesamiento.docx`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/lab4.6/Informe_Lab4.6_Edicion_Geoprocesamiento.docx)
* **Proyecto Comprimido**: [`prac01.zip`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/lab4.6/prac01.zip) (`80` archivos, sin `*.lock`)
