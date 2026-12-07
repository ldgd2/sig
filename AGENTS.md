# Protocolo del Asistente SIG - Reglas del Espacio de Trabajo

Este documento define el comportamiento estandarizado, formatos de entrega y protocolos de resolución para exámenes, prácticas y laboratorios de Sistemas de Información Geográfica (SIG / ArcGIS).

---

## 1. Entorno de Ejecución y Herramientas

* **Entorno Python / ArcGIS**: ArcGIS Desktop 10.8 instalado con Python 2.7.
  * Ejecutable obligatorio: `C:\Python27\ArcGIS10.8\python.exe`.
* **Motor Modular Local**: `c:\Users\ldgd2\Documents\universidad\SIG\exam\gis_engine.py` y módulos en `modules/`.
* **Extensiones Disponibles**: Spatial Analyst (`arcpy.CheckOutExtension("Spatial")`), 3D Analyst, Network Analyst.
* **Sobreescritura**: Siempre habilitar `arcpy.env.overwriteOutput = True`.

---

## 2. Protocolo de Formato de Respuestas para Plataformas Virtuales

Los exámenes virtuales (Moodle, plataformas universitarias) exigen un formato estricto:
1. **Solo Números**: Cuando el enunciado indique *"Introduzca solo números"*, entregar la cifra limpia sin unidades (sin "m", "km²", "ha") y sin separadores de miles (por ejemplo, `854800.58`, **no** `854.800,58`).
2. **Punto Decimal**: Utilizar siempre el punto `.` como separador decimal.
3. **Redondeo Estándar**: Dos decimales (`round(valor, 2)`) en mediciones y distancias; números enteros en recuentos y conteos.
4. **Tolerancia**: Incluir siempre el valor exacto y el rango de tolerancia habitual ($\pm 0.01$).
5. **Respuesta Rápida y Destacada**: Colocar el número en texto grande al inicio de la respuesta para que el usuario pueda copiarlo y pegarlo inmediatamente en la plataforma.

---

## 3. Estructura de Entregables Obligatoria

Cada vez que se resuelva un examen o conjunto de ejercicios:

### A. Directorio de Trabajo: `/examen/$examenN/`
Crear siempre una carpeta con el identificador del examen (ej: `/examen/Primer_Parcial/`, `/examen/Exa_2_1_2025/`) con tres archivos indispensables:
1. **`script.py`**: Código reproducible en Python 2.7 / ArcPy que automatiza el 100% de los geoprocesos, selecciones y cálculos.
2. **`README.md`**: Guía paso a paso explicando cómo se realiza y verifica la tarea en la interfaz gráfica de ArcMap (menús, botones de ArcToolbox, simbología, etiquetas, Data Frame Properties, Calculate Geometry, Field Calculator, Summarize).
3. **`answer.md`**: Cuadro limpio con las respuestas de cada pregunta, justificación matemática, fórmulas y desglose por entidad/manzano/provincia.

### B. Directorio de Entrega: `/Salida`
* Guardar obligatoriamente **todos los archivos intermedios y finales** generados en la carpeta `Salida/` (o subcarpetas `Salida/b/`, `Salida/c/` según pida la pregunta).
* Cada shapefile debe incluir todos sus archivos complementarios: `.shp`, `.dbf`, `.prj`, `.shx`, `.cpg`.
* Incluir las tablas de resultados en formato `.dbf` (`mediciones.dbf`, `tabla_areas.dbf`, `tabla_conteo.dbf`, `utilidades.dbf`).
* Si el examen pide comprimir para entrega, empaquetar en `.zip` excluyendo los archivos temporales de bloqueo (`*.lock`).

---

## 4. Estándares Técnicos Espaciales

1. **Sistemas de Coordenadas (CRS)**:
   * Bolivia / Santa Cruz / Beni: Generalmente **WGS 1984 UTM Zone 20S** (EPSG: `32720`).
   * La Paz / Cochabamba / Oruro / Potosí: Generalmente **WGS 1984 UTM Zone 19S** (EPSG: `32719`).
   * Capas base nacionales: Si los datos vienen en coordenadas geográficas (*GCS_WGS_1984*, grados), proyectar a UTM antes de calcular áreas o longitudes en metros/km, o usar proyecciones con `CalculateGeometry` referenciadas al Data Frame.
2. **Conteo Único y Sin Duplicados**:
   * Al contar puntos sobre límites territoriales o polígonos adyacentes, aplicar `Dissolve` o unión geométrica a los polígonos contenedores para garantizar que cada entidad se cuente o mida exactamente una sola vez.
3. **Auditoría de Valores Nulos**:
   * Al sumar atributos tabulares (como `VIVIENDA` o población), reportar explícitamente cuántos registros poseen dato y cuántos son nulos.

