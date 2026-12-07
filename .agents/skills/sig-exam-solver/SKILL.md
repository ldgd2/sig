---
name: sig-exam-solver
description: >-
  Use this skill whenever the user asks to solve, analyze, or verify a Geographic
  Information Systems (GIS) exam, quiz, practical test, or laboratory task
  involving ArcGIS, ArcMap, ArcPy, shapefiles, raster data, spatial queries, or
  attribute calculations.
---

# SIG Exam Solver & Geoprocessing Runbook

Esta habilidad proporciona el flujo de trabajo integral y estandarizado para resolver exámenes y prácticas de Sistemas de Información Geográfica (SIG / GIS) utilizando ArcGIS Desktop 10.8 y ArcPy sin margen de error.

---

## 1. Fase de Ingesta y Diagnóstico de Datos

Cuando el usuario comparta un enunciado (en texto o imagen):

1. **Localizar la carpeta del examen**:
   * Identificar la ruta de trabajo (ej. `C:\Users\ldgd2\Downloads\Datos\...`).
   * Listar los archivos disponibles (.shp, .dbf, .tif, .mxd, .jpg).
2. **Inspeccionar capas base**:
   * Comprobar sistema de referencia espacial (CRS): ¿Es proyectado (UTM Zona 20S/19S) o geográfico (GCS WGS 1984)?
   * Inspeccionar campos y tipos de datos mediante `gis_engine.py inspect(ruta)` o ArcPy.
   * Contar registros iniciales.

---

## 2. Flujo de Geoprocesamiento según el Tipo de Ejercicio

### A. Polígonos, Límites y Uniones Municipales/Provinciales
* **Selección por Atributos**:
  ```python
  where_clause = " \"NOM_MUN\" IN ('San Miguel de Velasco', 'San Rafael') "
  arcpy.Select_analysis(in_layer, out_selected, where_clause)
  ```
* **Proyección a Sistema Local**:
  ```python
  sr_utm = arcpy.SpatialReference(32720) # Zona 20S para Santa Cruz/Beni
  arcpy.Project_management(out_selected, out_projected, sr_utm)
  ```
* **Disolución (Dissolve)**:
  * Si se forma un nuevo municipio continuo, disolver sin campos agrupadores.
* **Cálculo de Perímetro y Área**:
  * Perímetro en metros: `SHAPE@LENGTH`.
  * Superficie en hectáreas: `SHAPE@AREA / 10000.0`.
  * Superficie en km²: `SHAPE@AREA / 1000000.0`.

### B. Recortes y Superficie Fluvial o Ambiental (Clip)
* **Evitar Duplicados de Límite**:
  * Disolver primero los polígonos del área de estudio antes de hacer `Clip` para que las islas o fronteras compartidas no dupliquen geometrías.
* **Recorte (Clip)**:
  ```python
  arcpy.Clip_analysis(capa_rios, mascara_disuelta, out_clip)
  ```
* **Disolver geometrías recortadas**: Asegura superficie continua sin traslape.

### C. Conteo y Suma Espacial de Puntos (Point-in-Polygon)
* **Selección Espacial**:
  ```python
  arcpy.MakeFeatureLayer_management(puntos_shp, "temp_lyr")
  arcpy.SelectLayerByLocation_management("temp_lyr", "INTERSECT", poligono_disuelto)
  ```
* **Puntos sobre límites**:
  * Al usar el polígono contenedor disuelto con relación `INTERSECT`, cada punto sobre la frontera se cuenta exactamente una vez.
* **Suma de Atributos (Viviendas, Población)**:
  * Sumar exclusivamente el campo numérico indicado (`VIVIENDA`), auditando si existen registros nulos.

### D. Tablas Relacionales, Precios y Lotes
* **Cruce de Tablas DBF**:
  * Cargar tablas en diccionarios de Python (`SearchCursor`) para asociar códigos de estado y zonas rápidamente.
* **Cálculo de Precios**:
  * Asignar PMC condicional según zona.
  * $PC = \text{Área} \times PMC$.
  * $PV = PC \times 1.20$.
  * $\text{Utilidad} = PV - PC$.
* **Resumen por Manzano (Summarize)**:
  * Agrupar por manzano (`MZ`) sumando únicamente los lotes vendidos (`Venta Contado` o `Venta Crédito`) y exportar a `Salida/utilidades.dbf`.

### E. Georreferenciación y Rutas Físicas
* **World File (.jgw / .tfw)**:
  * Calcular transformación afín de 1er orden ($RMS < 10\text{ m}$) respecto a puntos de control.
  * Escribir parámetros $A, D, B, E, C, F$ y copiar el `.prj`.
* **Cálculo de Tiempos y Velocidades**:
  $$t\text{ (minutos)} = \frac{\text{Distancia (km)}}{\text{Velocidad (km/h)}} \times 60$$

---

## 3. Generación Obligatoria de Entregables

Para cada examen resuelto:

### 1. Guardar en `/Salida`
* Guardar todas las capas intermedias y finales (`.shp`, `.dbf`, `.prj`, `.shx`, `.cpg`).
* Guardar la tabla de resultados solicitada (`.dbf`).
* Si el examen pide archivo comprimido, empaquetar la carpeta `Salida` en un archivo `.zip` limpio (sin archivos temporales `.lock`).

### 2. Guardar en `/examen/$examenN/`
Crear o actualizar la carpeta de control en el workspace con:
* **`script.py`**: Script en ArcPy ejecutable con `C:\Python27\ArcGIS10.8\python.exe`.
* **`README.md`**: Guía detallada con la ruta de menús en ArcMap para el usuario.
* **`answer.md`**: Respuestas limpias para copiar y pegar.

---

## 4. Estilo de Respuesta al Usuario

1. **Número en Grande**: El primer elemento visible de la respuesta debe ser la cifra final limpia, en negrita y encabezado grande.
2. **Tabla de Control**: Mostrar el valor exacto, unidades, redondeo a 2 decimales y rango de tolerancia.
3. **Evidencias Generadas**: Listar los archivos guardados en `/Salida`.
4. **Verificación ArcMap**: Explicar en 3 o 4 pasos cómo comprobar el resultado en la tabla de atributos o ventana de estadísticas de ArcMap.

