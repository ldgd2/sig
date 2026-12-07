# Lab3.2 - Georreferenciación Rutas (Exa_2_1_2025)

Guía completa para realizar y verificar la práctica en **ArcGIS Desktop (ArcMap)** paso a paso.

---

## 1. Archivos del Laboratorio
* **Ubicación**: `C:\Users\ldgd2\Downloads\Exa_2_1_2025\Exa_2_1_2025\`
* **Capa Vectorial**: `Paradas.shp` (puntos con proyección *WGS 1984 UTM Zone 20S*).
* **Ráster a Georreferenciar**: `Ruta_bus.jpg` (imagen con rutas verde, roja, naranja y las paradas P1 a P9).
* **Carpeta de Entrega**: `Salida/` (ya generada y comprimida en `Salida.zip`).

---

## 2. Paso a Paso: Cómo Georreferenciar en ArcMap (GUI)

Si el profesor pide hacerlo en pantalla o justificar el procedimiento:

1. **Abrir ArcMap** con un proyecto en blanco.
2. **Cargar `Paradas.shp`**:
   * Haz clic en **Add Data** $\rightarrow$ selecciona `Paradas.shp`.
   * En el Data Frame (Layers), haz clic derecho $\rightarrow$ **Properties** $\rightarrow$ pestaña **Coordinate System** $\rightarrow$ verifica que esté en `WGS 1984 UTM Zone 20S`.
3. **Activar Etiquetas de Paradas**:
   * Clic derecho en `Paradas` $\rightarrow$ **Properties** $\rightarrow$ pestaña **Labels** $\rightarrow$ marca **[x] Label features in this layer** $\rightarrow$ Label Field: **`Parada`**.
   * Verás los puntos con los nombres P1, P2, P3... P9.
4. **Cargar `Ruta_bus.jpg`**:
   * Haz clic en **Add Data** $\rightarrow$ selecciona `Ruta_bus.jpg`.
   * (Si sale advertencia de "Unknown Spatial Reference", dale clic a **OK**).
5. **Activar la Barra de Herramientas de Georreferenciación**:
   * Ve al menú superior: **Customize** $\rightarrow$ **Toolbars** $\rightarrow$ marca **Georeferencing**.
   * En el desplegable de la barra *Georeferencing*, asegúrate de que esté seleccionado: **`Ruta_bus.jpg`**.
6. **Ajustar la Imagen a la Pantalla**:
   * En la barra *Georeferencing*, haz clic en el menú desplegable **Georeferencing** $\rightarrow$ **Fit to Display** (Ajustar a la visualización).
   * La imagen aparecerá superpuesta en el área de los puntos.
7. **Agregar Puntos de Control (Add Control Points)**:
   * Haz clic en el icono **Add Control Points** (icono de dos cruces con flecha verde).
   * Haz **primer clic** (From point) en el centro del círculo de la parada en la imagen ráster.
   * Haz **segundo clic** (To point) en el punto correspondiente de la capa vectorial `Paradas.shp`.
   * Repite el proceso para los puntos clave:
     * Clic en **P1** del ráster $\rightarrow$ Clic en **P1** de `Paradas`
     * Clic en **P5** del ráster $\rightarrow$ Clic en **P5** de `Paradas`
     * Clic en **P7** del ráster $\rightarrow$ Clic en **P7** de `Paradas`
     * Clic en **P9** del ráster $\rightarrow$ Clic en **P9** de `Paradas`
     * Clic en **P4** del ráster $\rightarrow$ Clic en **P4** de `Paradas`
8. **Revisar la Tabla de Enlaces (Link Table)**:
   * Haz clic en el botón **View Link Table** (icono de tabla en la barra).
   * En **Transformation**, asegúrate de que esté en **1st Order Polynomial (Affine)**.
   * El error total (Total RMS Error) debe ser mínimo (menor a 10 metros).
9. **Guardar la Georreferenciación**:
   * Menú **Georeferencing** $\rightarrow$ **Update Georeferencing**.
   * *(Opcional)*: Si piden un nuevo ráster exportado, usa **Georeferencing** $\rightarrow$ **Rectify...** $\rightarrow$ guarda como TIFF en la carpeta `Salida`.

---

## 3. Verificación de las Respuestas en ArcMap

En la carpeta [`Salida/`](file:///C:/Users/ldgd2/Downloads/Exa_2_1_2025/Exa_2_1_2025/Salida) ya se generó la capa vectorial [`rutas.shp`](file:///C:/Users/ldgd2/Downloads/Exa_2_1_2025/Exa_2_1_2025/Salida/rutas.shp) con las mediciones exactas:

1. En ArcMap, haz clic en **Add Data** $\rightarrow$ carpeta **`Salida`** $\rightarrow$ selecciona **`rutas.shp`**.
2. Haz clic derecho sobre `rutas` $\rightarrow$ **Open Attribute Table**.
3. Verás la tabla con todas las respuestas calculadas:

| Nombre | Tramo | Longitud (m) | Distancia (km) | Velocidad (km/h) | Tiempo (min) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Ruta Verde** | P6 $\rightarrow$ P4 | **`1063.93`** | `1.06` | `20.0` | **`3.19`** |
| **Ruta Roja** | P4 $\rightarrow$ P2 | `149.65` | **`0.15`** | `5.0` | `1.80` |
| **Ruta Naranja** | P8 $\rightarrow$ P3 | `446.93` | `0.45` | `20.0` | `1.34` |
| **Recorrido P2 a P9** | P2 $\rightarrow$ P4 $\rightarrow$ P3 $\rightarrow$ P9 | `938.94` | `0.94` | Combinada | **`3.11`** |

---

## 4. Desglose Físico y Matemático de los Tiempos

### Pregunta 4: Tiempo de P2 a P9 (3 tramos)
El trayecto de la parada P2 a la parada P9 se compone de 3 segmentos con distintas velocidades:
1. **Tramo 1 (P2 a P4 - Ruta Roja)**:
   * Distancia: $149.65\text{ m} = 0.15\text{ km}$
   * Velocidad: $5\text{ km/h}$
   * Tiempo: $t_1 = \frac{0.15\text{ km}}{5\text{ km/h}} \times 60 = \mathbf{1.80\text{ min}}$
2. **Tramo 2 (P4 a P3 - Ruta Verde)**:
   * Distancia ($P_4 \rightarrow P_7 \rightarrow P_1 \rightarrow P_5 \rightarrow P_3$): $703.62\text{ m} = 0.7036\text{ km}$
   * Velocidad: $40\text{ km/h}$ (indicado en la etiqueta verde: *Velocidad 40 Km/hrs*)
   * Tiempo: $t_2 = \frac{0.7036\text{ km}}{40\text{ km/h}} \times 60 = \mathbf{1.06\text{ min}}$
3. **Tramo 3 (P3 a P9 - Ruta Naranja)**:
   * Distancia: $85.67\text{ m} = 0.0857\text{ km}$
   * Velocidad: $20\text{ km/h}$ (indicado en la etiqueta naranja: *Velocidad 20 Km/hrs*)
   * Tiempo: $t_3 = \frac{0.0857\text{ km}}{20\text{ km/h}} \times 60 = \mathbf{0.25\text{ min}}$

$$\text{Tiempo Total (P2 a P9)} = 1.80 + 1.06 + 0.25 = \mathbf{3.11\text{ minutos}}$$

---

## 5. Entrega en la Plataforma Virtual
El archivo comprimido ya fue creado automáticamente y está listo para subir:
* **Archivo de entrega**: [`C:\Users\ldgd2\Downloads\Exa_2_1_2025\Exa_2_1_2025\Salida.zip`](file:///C:/Users/ldgd2/Downloads/Exa_2_1_2025/Exa_2_1_2025/Salida.zip)
* Contiene el ráster georreferenciado (`Ruta_bus.jpg`, `Ruta_bus.jgw`, `Ruta_bus.prj`), la capa de líneas (`rutas.shp`, `dbf`, `prj`, `shx`) y la tabla de respuestas (`respuestas.dbf`).

