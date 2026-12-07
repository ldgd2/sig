# Lab 4.4 - Geoprocesamiento Ráster (`Lab05_4`)

Guía paso a paso para reproducir y verificar toda la práctica en **ArcGIS Desktop 10.8 (ArcMap / ArcToolbox)** y mediante el script automatizado [`script.py`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/examen/Lab4.4/script.py).

---

## 1. Datos de Entrada y Carpeta de Salida
* **Proyecto ArcMap**: [`lab05_4.mxd`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/lab4.4/Lab05_4/lab05_4.mxd)
* **Ráster DEM base**: `DatosScz\dem_scz` (Esri GRID, `GCS_WGS_1984`, `338` a `1167` msnm).
* **Máscara de corte**: `DatosScz\area_estudio.shp` (`WGS_1984_UTM_Zone_20S`, 1 polígono de `44,197.09 ha`).
* **Carpeta de salidas**: [`Salida/`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/lab4.4/Lab05_4/Salida)

---

## 2. Procedimiento en ArcMap (GUI)

### Inciso 1: Proyectar DEM a WGS84 UTM 20S (`30 x 30 m`)
1. Ir a **ArcToolbox $\rightarrow$ Data Management Tools $\rightarrow$ Projections and Transformations $\rightarrow$ Raster $\rightarrow$ Project Raster**.
2. Configurar:
   * **Input Raster**: `DatosScz\dem_scz`
   * **Output Raster Dataset**: `Salida\dem_scz_UTm20S.tif` *(se usa `.tif` porque `dem_scz_UTm20S` tiene 14 caracteres y Esri GRID admite máximo 13)*.
   * **Output Coordinate System**: `WGS_1984_UTM_Zone_20S` (EPSG: `32720`).
   * **Resampling Technique**: `NEAREST`.
   * **Output Cell Size**: `X = 30`, `Y = 30`.
3. Ejecutar **OK**. Verificar en *Properties $\rightarrow$ Source* que el tamaño de celda sea `(30, 30)` y el sistema `WGS_1984_UTM_Zone_20S`.

### Inciso 2: Cortar con máscara `area_estudio.shp`
1. Activar la extensión: menú **Customize $\rightarrow$ Extensions...** $\rightarrow$ marcar **Spatial Analyst**.
2. Ir a **ArcToolbox $\rightarrow$ Spatial Analyst Tools $\rightarrow$ Extraction $\rightarrow$ Extract by Mask**.
3. Configurar:
   * **Input raster**: `Salida\dem_scz_UTm20S.tif`
   * **Input raster or feature mask data**: `DatosScz\area_estudio.shp`
   * **Output raster**: `Salida\corte_dem.tif`
4. Ejecutar **OK**. El recorte produce `633 x 781` píxeles (`491,064` celdas válidas) con cotas entre `365` y `498` msnm.

### Inciso 3: Reclasificar `corte_dem`
1. Ir a **ArcToolbox $\rightarrow$ Spatial Analyst Tools $\rightarrow$ Reclass $\rightarrow$ Reclassify**.
2. Configurar:
   * **Input raster**: `Salida\corte_dem.tif`
   * **Reclass field**: `VALUE`
   * Hacer clic en **Classify...** $\rightarrow$ 4 clases manuales y editar la tabla:
     * `365 - 400` $\rightarrow$ **`7`**
     * `401 - 440` $\rightarrow$ **`5`**
     * `441 - 470` $\rightarrow$ **`3`**
     * `471 - 496` *(extendido a `498` para incluir los 2 píxeles aislados de 497 y 498)* $\rightarrow$ **`1`**
   * Marcar **Change missing values to NoData**.
   * **Output raster**: `Salida\corte_dem_r.tif`

### Inciso 4: Colocar etiquetas en `corte_dem_r`
*(Nota: el enunciado menciona `corte_pobla_r` por error tipográfico de plantilla, correspondiendo a `corte_dem_r` por tratarse de msnm).*
1. **En la simbología (TOC)**: Clic derecho en `corte_dem_r.tif` $\rightarrow$ **Properties $\rightarrow$ Symbology $\rightarrow$ Unique Values** (`VALUE`), editar la columna **Label**:
   * `1` $\rightarrow$ `365 a 400 msnm`
   * `3` $\rightarrow$ `401 a 440 msnm`
   * `5` $\rightarrow$ `441 a 470 msnm`
   * `7` $\rightarrow$ `471 a 496 msnm`
2. **En la tabla de atributos (VAT)**: Clic derecho $\rightarrow$ **Open Attribute Table $\rightarrow$ Table Options $\rightarrow$ Add Field** (`ETIQUETA`, tipo `Text`, longitud `30`) y rellenar las 4 filas con las etiquetas exactas anteriores.

---

## 3. Entregables Generados
* **Documento Word**: [`Informe_Lab4.4_Geoprocesamiento.docx`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/lab4.4/Informe_Lab4.4_Geoprocesamiento.docx)
* **Proyecto comprimido**: [`Lab05_4.zip`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/lab4.4/Lab05_4.zip) (60 archivos, sin bloqueos `*.lock`)
