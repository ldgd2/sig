# Respuestas Oficiales - Examen Primer Parcial

Formato exacto para introducir en la plataforma virtual: **solo números, sin unidades ni separadores de miles, punto como separador decimal**.

---

## Pregunta a.1: Perímetro de Rafamigue (en metros)
```text
854800.58
```

| Medición | Valor Exacto | Unidad | Formato Plataforma |
| :--- | :---: | :---: | :---: |
| **Perímetro de Rafamigue** | **`854800.58`** | metros | **`854800.58`** |
| **Superficie de Rafamigue** | **`1927524.59`** | hectáreas | **`1927524.59`** |

*Evidencias guardadas en: `/Salida` (`seleccion_municipios.shp`, `rafamigue.shp`, `mediciones_rafamigue.dbf`).*

---

## Pregunta b: Superficie Total de Ríos Mayores (en km²)
```text
487.69
```

| Medición | Valor Exacto | Unidad | Formato Plataforma |
| :--- | :---: | :---: | :---: |
| **Superficie total de ríos mayores** | **`487.69`** | km² | **`487.69`** |

*(Valor exacto calculado en WGS 1984 UTM Zone 20S: `487.685056` km²).*  
*Evidencias guardadas en: `Salida/b/` (`municipios_beni.shp`, `municipios_disueltos.shp`, `rios_mayores_clip.shp`, `rios_mayores_utm20s.shp`, `tabla_areas.dbf`).*

---

## Pregunta c: Total de Centros Poblados (en Murillo, Sur Yungas y Caranavi)
```text
1164
```

| Medición / Conteo | Valor Exacto | Unidad | Formato Plataforma |
| :--- | :---: | :---: | :---: |
| **Total de centros poblados** | **`1164`** | número entero | **`1164`** |

*Evidencias guardadas en: `Salida/c/` (`provincias_seleccionadas.shp`, `provincias_disueltas.shp`, `centros_poblados_seleccionados.shp`, `tabla_conteo.dbf`).*

---

## Pregunta d: Total de Viviendas en Centros Poblados (en Caranavi y Larecaja)
```text
41191
```

| Medición / Suma | Valor Exacto | Unidad | Formato Plataforma |
| :--- | :---: | :---: | :---: |
| **Total de viviendas** | **`41191`** | número entero | **`41191`** |

### Desglose y Control de Datos:
* **Total de Centros Poblados en el ámbito**: `997`
* **Centros Poblados con dato de vivienda**: `997`
* **Centros Poblados sin dato (Nulos)**: **`0`** *(todos los registros cuentan con información)*
* **Provincia Caranavi**: `16303` viviendas (`430` centros poblados)
* **Provincia Larecaja**: `24888` viviendas (`567` centros poblados)
* **Suma Total**: $16303 + 24888 = \mathbf{41191}$

*Evidencias guardadas en: `Salida/d/` (`provincias_seleccionadas.shp`, `provincias_disueltas.shp`, `centros_poblados_seleccionados.shp`, `tabla_suma_viviendas.dbf`).*
