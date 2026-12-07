# Lab 4.3 - Geoprocesamiento de Densidad Poblacional (`Lab05_3`)

Guía paso a paso para realizar y verificar la práctica en **ArcGIS Desktop 10.8 (ArcMap / ArcToolbox)** y mediante el script automatizado [`script.py`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/examen/Lab4.3/script.py).

---

## 1. Datos de Entrada y Capas Base
* **Proyecto ArcMap**: [`lab05_3.mxd`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/Lab05_3/lab05_3.mxd) (Data Frame: `Lab05_3`, `WGS_1984_UTM_Zone_20S`).
* **Capa Vectorial de Entrada**: `DatosScz/scz_pobla_proj.shp` (548 polígonos, campo: `Densidad`).
* **Máscara de Extracción**: `DatosScz/area_estudio.shp` (polígono envolvente).
* **Carpeta de Salidas**: [`Salida/`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/Lab05_3/Salida)

---

## 2. Procedimiento en ArcMap (GUI)

### Inciso 1: Convertir Polígono a Ráster (`scz_pobla`)
1. Abrir **`lab05_3.mxd`** en ArcMap.
2. Ir a **ArcToolbox $\rightarrow$ Conversion Tools $\rightarrow$ To Raster $\rightarrow$ Polygon to Raster**.
3. Configurar:
   * **Input Features**: `scz_pobla_proj` (o seleccionar desde `DatosScz\scz_pobla_proj.shp`).
   * **Value field**: `Densidad`.
   * **Output Raster Dataset**: `Salida\scz_pobla` (formato Esri GRID o `scz_pobla.tif`).
   * **Cell assignment type**: `CELL_CENTER`.
   * **Cellsize**: `30`.
4. Clic en **OK**.
   * *Verificación*: Clic derecho en `scz_pobla` $\rightarrow$ *Properties $\rightarrow$ Source*. Verificar que *Cell Size* sea `(30, 30)` y que los valores vayan de `0` a `6`.

---

### Inciso 2: Reclasificar Valores (`scz_pobla_r`)
1. Activar extensión: Menú superior **Customize $\rightarrow$ Extensions...** $\rightarrow$ marcar **Spatial Analyst**.
2. Ir a **ArcToolbox $\rightarrow$ Spatial Analyst Tools $\rightarrow$ Reclass $\rightarrow$ Reclassify**.
3. Configurar:
   * **Input raster**: `Salida\scz_pobla`.
   * **Reclass field**: `VALUE`.
   * En la tabla de mapeo:
     * `0` $\rightarrow$ **`NoData`**
     * `1 - 2` $\rightarrow$ **`1`**
     * `3 - 4` $\rightarrow$ **`2`**
     * `5` $\rightarrow$ **`3`**
     * `6` $\rightarrow$ **`4`**
   * Marcar la casilla **Change missing values to NoData**.
   * **Output raster**: `Salida\scz_pobla_r` (formato Esri GRID o `scz_pobla_r.tif`).
4. Clic en **OK**.

---

### Inciso 3: Cortar por Máscara con `area_estudio` (`corte_pobla_r`)
1. Ir a **ArcToolbox $\rightarrow$ Spatial Analyst Tools $\rightarrow$ Extraction $\rightarrow$ Extract by Mask**.
2. Configurar:
   * **Input raster**: `Salida\scz_pobla_r`.
   * **Input raster or feature mask data**: `DatosScz\area_estudio.shp`.
   * **Output raster**: `Salida\corte_pobla_r` (formato Esri GRID o `corte_pobla_r.tif`).
3. Clic en **OK**.

---

### Inciso 4: Asignar Etiquetas de Densidad
1. **En la Tabla de Contenidos (TOC) / Simbología**:
   * Clic derecho sobre `corte_pobla_r` $\rightarrow$ **Properties $\rightarrow$ Symbology $\rightarrow$ Unique Values** (*Value Field: VALUE*).
   * En la columna **Label**, escribir:
     * Para valor `1`: **`Densidad Baja`**
     * Para valor `2`: **`Densidad Media`**
     * Para valor `3`: **`Densidad Media Alta`**
     * Para valor `4`: **`Densidad Alta`**
   * Clic en **Aplicar** y **Aceptar**.
2. **En la Tabla de Atributos del Ráster (VAT)**:
   * Clic derecho en `corte_pobla_r` $\rightarrow$ **Open Attribute Table**.
   * En *Table Options* $\rightarrow$ **Add Field...** $\rightarrow$ Nombre: **`ETIQUETA`**, Tipo: **`Text`**, Longitud: **`30`**.
   * Rellenar las 4 filas con los textos indicados.

---

## 3. Entregables Generados
* **Documento Word**: [`Informe_Lab4.3_Geoprocesamiento_Poblacion.docx`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/Lab05_3/Informe_Lab4.3_Geoprocesamiento_Poblacion.docx)
* **Proyecto Comprimido**: [`Lab05_3.zip`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/Lab05_3.zip) (sin archivos `.lock`)
