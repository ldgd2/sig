# -*- coding: utf-8 -*-
import os
import sys
import arcpy

data_dir = r"C:\Users\ldgd2\Downloads\Datos\Datos"
salida_c = os.path.join(data_dir, "Salida", "c")
if not os.path.exists(salida_c):
    os.makedirs(salida_c)

arcpy.env.workspace = data_dir
arcpy.env.overwriteOutput = True

# 1. Seleccionar las 3 provincias de La Paz
prov_shp = os.path.join(data_dir, "limite_provincial.shp")
where_prov = " \"NOM_PROV\" IN ('Murillo', 'Sur Yungas', 'Caranavi') "

sel_prov = os.path.join(salida_c, "provincias_seleccionadas.shp")
arcpy.Select_analysis(prov_shp, sel_prov, where_prov)
print("[OK] Provincias seleccionadas: %s" % arcpy.GetCount_management(sel_prov)[0])

# Disolver las 3 provincias en una sola entidad para garantizar conteo unico
prov_dissolve = os.path.join(salida_c, "provincias_disueltas.shp")
arcpy.Dissolve_management(sel_prov, prov_dissolve)

# 2. Seleccion Espacial de Centros Poblados (Select by Location)
cp_shp = os.path.join(data_dir, "centros_poblados.shp")
cp_lyr = "temp_centros_poblados_lyr"
if arcpy.Exists(cp_lyr):
    arcpy.Delete_management(cp_lyr)
arcpy.MakeFeatureLayer_management(cp_shp, cp_lyr)

# Metodo A: Select Layer By Location con INTERSECT contra las 3 provincias
arcpy.SelectLayerByLocation_management(cp_lyr, "INTERSECT", sel_prov)
count_intersect_sel = int(arcpy.GetCount_management(cp_lyr)[0])

# Metodo B: Select Layer By Location con INTERSECT contra provincias disueltas
arcpy.SelectLayerByLocation_management(cp_lyr, "INTERSECT", prov_dissolve)
count_intersect_diss = int(arcpy.GetCount_management(cp_lyr)[0])

# Metodo C: COMPLETELY_WITHIN
arcpy.SelectLayerByLocation_management(cp_lyr, "COMPLETELY_WITHIN", prov_dissolve)
count_within = int(arcpy.GetCount_management(cp_lyr)[0])

# Metodo D: Clip
cp_clip = os.path.join(salida_c, "centros_poblados_clip.shp")
arcpy.Clip_analysis(cp_shp, prov_dissolve, cp_clip)
count_clip = int(arcpy.GetCount_management(cp_clip)[0])

print("=== CONTEOS DE CENTROS POBLADOS ===")
print("Select by Location (INTERSECT vs provincias):          %d" % count_intersect_sel)
print("Select by Location (INTERSECT vs prov disueltas):      %d" % count_intersect_diss)
print("Select by Location (COMPLETELY_WITHIN prov disueltas): %d" % count_within)
print("Clip Analysis (puntos dentro de mascara):              %d" % count_clip)

# 3. Guardar la seleccion oficial en Salida/c/centros_poblados_seleccionados.shp
sel_cp_shp = os.path.join(salida_c, "centros_poblados_seleccionados.shp")
arcpy.SelectLayerByLocation_management(cp_lyr, "INTERSECT", sel_prov)
arcpy.CopyFeatures_management(cp_lyr, sel_cp_shp)
print("[OK] Capa guardada en: %s" % sel_cp_shp)

# Conteo por cada provincia individual para desglose
for p in ['Murillo', 'Sur Yungas', 'Caranavi']:
    temp_p = "temp_" + p.replace(" ", "_")
    arcpy.MakeFeatureLayer_management(prov_shp, temp_p, " \"NOM_PROV\" = '%s' " % p)
    arcpy.SelectLayerByLocation_management(cp_lyr, "INTERSECT", temp_p)
    cnt_p = int(arcpy.GetCount_management(cp_lyr)[0])
    print("  - Provincia %s: %d centros poblados" % (p, cnt_p))
    arcpy.Delete_management(temp_p)

# 4. Crear tabla de conteo exigida en Salida/c/tabla_conteo.dbf
tbl_conteo = os.path.join(salida_c, "tabla_conteo.dbf")
if arcpy.Exists(tbl_conteo):
    arcpy.Delete_management(tbl_conteo)

arcpy.CreateTable_management(salida_c, "tabla_conteo.dbf")
arcpy.AddField_management(tbl_conteo, "AMBITO", "TEXT", field_length=60)
arcpy.AddField_management(tbl_conteo, "TOTAL_CP", "LONG")

with arcpy.da.InsertCursor(tbl_conteo, ["AMBITO", "TOTAL_CP"]) as cur:
    cur.insertRow(("Provincias Murillo, Sur Yungas y Caranavi", count_intersect_sel))

print("[OK] Tabla Salida/c/tabla_conteo.dbf creada.")
arcpy.Delete_management(cp_lyr)

