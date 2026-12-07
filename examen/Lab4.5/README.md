# Lab 4.5 - Mapa de Vulnerabilidad de Santa Cruz (`Lab05_5`)

Guía paso a paso para realizar y verificar la práctica en **ArcGIS Desktop 10.8 (ArcMap / ArcToolbox)** y mediante el script automatizado [`script.py`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/examen/Lab4.5/script.py).

---

## 1. Datos de Entrada y Proyecto Base
* **Proyecto ArcMap**: [`lab05_5.mxd`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/Lab05_5/lab05_5.mxd) (Data Frame: `Vulnerabilidad`, `WGS_1984_UTM_Zone_20S`).
* **Capas Ráster base** en `DatosScz/`:
  * `corte_pobla_r`: Densidad poblacional (valores `1` a `4`).
  * `corte_vias_r`: Red vial urbana (valores `1` a `5`).
  * `corte_infr_r`: Inmuebles e infraestructura construida cerca al río (valores `1` a `5`).
* **Capa Vectorial de Referencia**: `DatosScz/poliRio_2000.shp` (Cauce del Río Piraí).
* **Directorio de Entrega**: [`Salida/`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/Lab05_5/Salida)

---

## 2. Procedimiento Paso a Paso en ArcMap (GUI)

### Inciso 1: Suma de Capas con Raster Calculator (`vulne_scz`)
1. Abrir **`lab05_5.mxd`** en ArcMap.
2. Activar la extensión: Menú superior **Customize $\rightarrow$ Extensions...** $\rightarrow$ marcar **Spatial Analyst**.
3. Ir a **ArcToolbox $\rightarrow$ Spatial Analyst Tools $\rightarrow$ Map Algebra $\rightarrow$ Raster Calculator**.
4. En el área de expresión, hacer doble clic en las capas para formar:
   ```text
   "corte_pobla_r" + "corte_vias_r" + "corte_infr_r"
   ```
5. En **Output raster**, guardar en `Salida/` con el nombre `vulne_scz` (o `vulne_scz.tif`).
6. Clic en **OK**.
   * *Verificación*: Clic derecho en `vulne_scz` $\rightarrow$ *Properties $\rightarrow$ Source*. Los valores mínimo y máximo deben ser exactamente **`3`** y **`11`**, con un total de **`585` celdas** evaluadas (`52.65 hectáreas`).

---

### Inciso 2: Reclasificar el Archivo de Vulnerabilidad (`vulnera_r`)
1. Ir a **ArcToolbox $\rightarrow$ Spatial Analyst Tools $\rightarrow$ Reclass $\rightarrow$ Reclassify**.
2. Configurar:
   * **Input raster**: `Salida\vulne_scz`
   * **Reclass field**: `VALUE`
   * Clic en el botón **Classify...**:
     * Seleccionar *Classes: 3* (método *Manual*).
     * En la tabla de rangos (*Old values* $\rightarrow$ *New values*):
       * `3 - 5` $\rightarrow$ **`1`**
       * `6 - 8` $\rightarrow$ **`2`**
       * `9 - 11` $\rightarrow$ **`3`**
   * Marcar la casilla **Change missing values to NoData**.
   * **Output raster**: `Salida\vulnera_r` (o `vulnera_r.tif`).
3. Clic en **OK**.

---

### Inciso 3: Asignar Etiquetas y Simbología de Vulnerabilidad
1. **En la Tabla de Contenidos (TOC) / Simbología**:
   * Clic derecho sobre `vulnera_r` $\rightarrow$ **Properties $\rightarrow$ Symbology $\rightarrow$ Unique Values** (*Value Field: VALUE*).
   * En la columna **Label**, escribir:
     * Para valor `1`: **`1 Baja`** $\rightarrow$ color Verde.
     * Para valor `2`: **`2 Media`** $\rightarrow$ color Amarillo.
     * Para valor `3`: **`3 Alta`** $\rightarrow$ color Rojo.
   * Pulsar **Aplicar** y **Aceptar**.
2. **En la Tabla de Atributos del Ráster (VAT)**:
   * Clic derecho en `vulnera_r` $\rightarrow$ **Open Attribute Table**.
   * En *Table Options* $\rightarrow$ **Add Field...**:
     * Name: **`ETIQUETA`**, Type: **`Text`**, Length: **`20`**.
   * Iniciar edición o usar *Field Calculator* para llenar las etiquetas correspondientes:
     * Valor `1` $\rightarrow$ `"1 Baja"`
     * Valor `2` $\rightarrow$ `"2 Media"`
     * Valor `3` $\rightarrow$ `"3 Alta"`

---

## 3. Entregables Generados

* **Documento Word Explicativo**: [`Informe_Lab4.5_Vulnerabilidad_Santa_Cruz.docx`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/Lab05_5/Informe_Lab4.5_Vulnerabilidad_Santa_Cruz.docx)
* **Proyecto Comprimido**: [`Lab05_5.zip`](file:///c:/Users/ldgd2/Documents/universidad/SIG/exam/lab/Lab05_5.zip) (sin archivos `.lock`)
