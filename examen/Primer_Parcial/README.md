# Examen Primer Parcial - SIG: Guía Paso a Paso en ArcMap

Guía completa de resolución, verificación y visualización en **ArcGIS Desktop (ArcMap)** paso a paso.

---

## 1. Datos del Examen
* **Ubicación de Datos**: `C:\Users\ldgd2\Downloads\Datos\Datos\`
* **Sistema de Coordenadas Requerido**: **WGS 1984 UTM Zone 20S** (EPSG: 32720).

---

## 2. Pregunta a.1: Municipio 'Rafamigue' (Santa Cruz)
* Perímetro en metros: **`854800.58`** m.
* Área en hectáreas: **`1927524.59`** ha.
* Evidencias en: `Salida/`

---

## 3. Pregunta b: Ríos Mayores en Municipios de Beni (km²)
* Superficie total: **`487.69`** km².
* Evidencias en: `Salida/b/`

---

## 4. Pregunta c: Centros Poblados en Provincias de La Paz (Conteo Entero)
* Total centros poblados: **`1164`**.
* Evidencias en: `Salida/c/`

---

## 5. Pregunta d: Total de Viviendas en Caranavi y Larecaja

### Paso 1: Seleccionar las provincias de Caranavi y Larecaja
1. Menú **Selection** $\rightarrow$ **Select By Attributes...**.
2. Layer: **`limite_provincial`**.
3. Consulta SQL:
   ```sql
   "NOM_PROV" IN ('Caranavi', 'Larecaja')
   ```
4. Exportar selección:
   * Clic derecho en `limite_provincial` $\rightarrow$ **Data** $\rightarrow$ **Export Data...** $\rightarrow$ Guardar como: `Salida/d/provincias_seleccionadas.shp`.

### Paso 2: Disolver las Provincias (Límites Continuos)
1. Menú **Geoprocessing** $\rightarrow$ **Dissolve**.
2. Input: `provincias_seleccionadas.shp`.
3. Output: `Salida/d/provincias_disueltas.shp`.
4. Dejar campos de disolución vacíos $\rightarrow$ OK.

### Paso 3: Selección Espacial (Select By Location)
1. Menú **Selection** $\rightarrow$ **Select By Location...**:
   * **Selection method**: `select features from`.
   * **Target layer(s)**: Marca `centros_poblados`.
   * **Source layer**: `provincias_disueltas`.
   * **Spatial selection method**: `intersect the source layer feature`.
2. Clic en **Apply**.
3. Exportar la selección:
   * Clic derecho en `centros_poblados` $\rightarrow$ **Data** $\rightarrow$ **Export Data...** $\rightarrow$ Export: **Selected features** $\rightarrow$ Guardar como: `Salida/d/centros_poblados_seleccionados.shp`.

### Paso 4: Calcular la Suma del Atributo `VIVIENDA`
1. Abre la tabla de atributos de `centros_poblados_seleccionados`.
2. Haz clic derecho sobre el encabezado del campo **`VIVIENDA`** $\rightarrow$ **Statistics...**:
   * **Count**: `997`
   * **Nulls**: `0` (ningún centro carece de dato).
   * **Sum**: **`41191`** (Total de viviendas).

---

## 6. Archivos Guardados en `/Salida/d/`
1. `provincias_seleccionadas.shp` (Caranavi y Larecaja).
2. `provincias_disueltas.shp` (Polígono unificado de ambas provincias).
3. `centros_poblados_seleccionados.shp` (Los 997 puntos con sus viviendas).
4. `tabla_suma_viviendas.dbf` (Tabla resumen certificando la suma oficial de 41.191 viviendas y 0 nulos).
