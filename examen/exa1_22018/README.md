# Examen: exa1_22018 (Sistemas de Información Geográfica)

Este documento detalla cómo verificar y visualizar todas las actividades resueltas en **ArcGIS Desktop (ArcMap)** paso a paso.

---

## 1. Cómo abrir el proyecto
1. Ve a la carpeta donde descomprimiste el examen:
   ```text
   C:\Users\ldgd2\Downloads\exa1_22018\exa1_22018\
   ```
2. Haz doble clic sobre el archivo de proyecto: **`exa1_22018.mxd`**.
3. Se abrirá ArcMap con la capa de polígonos **`lotes`** en el sistema de coordenadas *WGS 1984 UTM Zone 20S*.

---

## 2. Actividad 1: Simbología por Estado y Etiquetas (15 ptos)

### A. Visualizar cada lote con diferentes colores según su estado
1. En la **Table of Contents** (panel izquierdo), haz **clic derecho** sobre la capa `lotes` y selecciona **Properties...**.
2. Dirígete a la pestaña **Symbology**.
3. En el menú de la izquierda (Show:), selecciona **Categories** $\rightarrow$ **Unique values**.
4. En el desplegable **Value Field**, selecciona el campo: **`ESTADO_DES`**.
5. Haz clic en el botón inferior **Add All Values**.
   * Verás que se cargan los 6 estados con colores distintivos:
     * *Disponible*
     * *No se vende*
     * *Reservado*
     * *Venta Contado*
     * *Venta Crédito*
     * *Revertido*
6. Elige una rampa de color agradable o personalizada.

### B. Mostrar la etiqueta con el `id_lote`
1. Sin salir de la ventana **Layer Properties**, haz clic en la pestaña **Labels**.
2. Marca la casilla superior: **[x] Label features in this layer**.
3. En **Method**, deja *Label all the features the same way*.
4. En **Text String** $\rightarrow$ **Label Field**, selecciona: **`Id_Lote`**.
5. Elige un tamaño de letra legible (ej. 8 pt) y color oscuro.
6. Haz clic en **Apply** y luego en **OK**.
7. Verás en el mapa cada lote coloreado según su estado y su número de lote centrado.

---

## 3. Actividad 2 y 3: Precios por Metro Cuadrado, PC y PV (50 ptos)

### Verificación en la Tabla de Atributos
1. Haz **clic derecho** sobre la capa `lotes` $\rightarrow$ **Open Attribute Table**.
2. Desplázate horizontalmente hacia la derecha. Verás los campos calculados automáticamente:
   * **`ZONA_DES`**: Nombre de la zona (ej. *Zona A, Zona B, Zona C...*).
   * **`AREA_M2`**: Superficie del lote calculada geométricamente en $m^2$.
   * **`PMC`**: Precio por metro cuadrado asignado según la zona:
     * Zonas A y C: `15.25 Bs`
     * Zonas B y G: `12.75 Bs`
     * Zonas D, E y F: `13.50 Bs`
   * **`PC`**: Precio Catastral = $\text{AREA\_M2} \times \text{PMC}$.
   * **`PV`**: Precio de Venta = $\text{PC} \times 1.20$ (20% adicional).
   * **`UTILIDAD`**: Ganancia del lote = $\text{PV} - \text{PC} = 0.20 \times \text{PC}$.

> **Paso a paso manual si te preguntan en examen oral o captura:**
> * Para calcular área: Clic derecho en encabezado de campo $\rightarrow$ *Calculate Geometry...* $\rightarrow$ Property: *Area*, Units: *Square Meters*.
> * Para calcular PC: Clic derecho en campo `PC` $\rightarrow$ *Field Calculator...* $\rightarrow$ Expresión: `[AREA_M2] * [PMC]`.
> * Para calcular PV: Clic derecho en campo `PV` $\rightarrow$ *Field Calculator...* $\rightarrow$ Expresión: `[PC] * 1.2`.

---

## 4. Actividad 4: Archivo `Salida/utilidades.dbf` (35 ptos)

### Cómo visualizar y verificar la tabla de utilidades por manzano
1. En ArcMap, en la barra de herramientas estándar, haz clic en el botón **Add Data** (icono con cruz amarilla).
2. Navega a la subcarpeta **`Salida`** dentro del proyecto y selecciona **`utilidades.dbf`**.
3. Haz clic en **Add**.
4. La tabla aparecerá en la *Table of Contents* bajo la pestaña de tablas (icono inferior).
5. Haz clic derecho sobre **`utilidades`** $\rightarrow$ **Open**.
6. Verás las columnas:
   * **`MZ`**: Número de manzano (1, 2, 3... hasta 67).
   * **`UTILIDAD`**: Suma acumulada de la utilidad generada exclusivamente por los lotes **Vendidos** (*Venta Contado* y *Venta Crédito*) en ese manzano.
   * **`CANT_VEND`**: Cantidad de lotes vendidos en ese manzano.

### Verificación del total general de utilidad
1. En la tabla abierta de `utilidades.dbf`, haz clic derecho sobre el encabezado del campo **`UTILIDAD`** $\rightarrow$ **Statistics...**
2. En la ventana emergente verás:
   * **Count**: `67` (los 67 manzanos con ventas).
   * **Sum**: **`420677.73` Bs.** (Utilidad total exacta).

---

## 5. Verificación de Rutas Relativas y Guardado Final
1. En el menú superior de ArcMap: **File** $\rightarrow$ **Map Document Properties...**.
2. Verifica que esté marcada la opción:
   * **[x] Store relative pathnames to data sources**.
3. Haz clic en **OK**.
4. Guarda el proyecto: **File** $\rightarrow$ **Save** (o `Ctrl + S`).

---

## 6. Preparación para entrega en Plataforma Virtual
1. Cierra ArcMap para liberar cualquier archivo temporal o candado (`.lock`).
2. Ve a la carpeta `C:\Users\ldgd2\Downloads\exa1_22018`.
3. Haz clic derecho sobre la carpeta **`exa1_22018`** $\rightarrow$ **Enviar a** $\rightarrow$ **Carpeta comprimida (en zip)** (o compresión con WinRAR/7-Zip).
4. Sube el archivo `.zip` o `.rar` resultante a la plataforma virtual.
