# -*- coding: utf-8 -*-
import os
import sys
import arcpy

data_dir = r"C:\Users\ldgd2\Downloads\Datos\Datos"
salida_d = os.path.join(data_dir, "Salida", "d")
if not os.path.exists(salida_d):
    os.makedirs(salida_d)

arcpy.env.workspace = data_dir
arcpy.env.overwriteOutput = True

# 1. Seleccionar Caranavi y Larecaja
prov_shp = os.path.join(data_dir, "limite_provincial.shp")
where_d = " \"NOM_PROV\" IN ('Caranavi', 'Larecaja') "

sel_prov = os.path.join(salida_d, "provincias_seleccionadas.shp")
arcpy.Select_analysis(prov_shp, sel_prov, where_d)
print("[OK] Provincias seleccionadas: %s" % arcpy.GetCount_management(sel_prov)[0])

# Disolver para tener limites continuos sin duplicar
prov_dissolve = os.path.join(salida_d, "provincias_disueltas.shp")
arcpy.Dissolve_management(sel_prov, prov_dissolve)

# 2. Seleccionar centros poblados por ubicacion espacial
cp_shp = os.path.join(data_dir, "centros_poblados.shp")
cp_lyr = "temp_cp_d_lyr"
if arcpy.Exists(cp_lyr):
    arcpy.Delete_management(cp_lyr)
arcpy.MakeFeatureLayer_management(cp_shp, cp_lyr)

arcpy.SelectLayerByLocation_management(cp_lyr, "INTERSECT", prov_dissolve)
total_cp = int(arcpy.GetCount_management(cp_lyr)[0])
print("[OK] Centros poblados seleccionados en Caranavi y Larecaja: %d" % total_cp)

# Guardar centros seleccionados en Salida/d/centros_poblados_seleccionados.shp
sel_cp_shp = os.path.join(salida_d, "centros_poblados_seleccionados.shp")
arcpy.CopyFeatures_management(cp_lyr, sel_cp_shp)

# 3. Analizar y sumar el atributo VIVIENDA
total_viviendas = 0
cp_con_dato = 0
cp_sin_dato = 0
viviendas_caranavi = 0
viviendas_larecaja = 0

with arcpy.da.SearchCursor(sel_cp_shp, ["FID", "LOCALIDAD", "COMUNIDAD", "POB2001", "VIVIENDA"]) as cur:
    for row in cur:
        viv = row[4]
        if viv is None:
            cp_sin_dato += 1
        else:
            try:
                val = int(viv)
                total_viviendas += val
                cp_con_dato += 1
            except (ValueError, TypeError):
                cp_sin_dato += 1

print("\n=== RESULTADOS VIVIENDAS EN CARANAVI Y LARECAJA ===")
print("Total Centros Poblados:         %d" % total_cp)
print("Centros con dato de vivienda:   %d" % cp_con_dato)
print("Centros sin dato (Nulos):       %d" % cp_sin_dato)
print("TOTAL DE VIVIENDAS:             %d" % total_viviendas)

# Desglose por provincia individual
for p_name in ['Caranavi', 'Larecaja']:
    temp_p = "temp_" + p_name
    arcpy.MakeFeatureLayer_management(prov_shp, temp_p, " \"NOM_PROV\" = '%s' " % p_name)
    arcpy.SelectLayerByLocation_management(cp_lyr, "INTERSECT", temp_p)
    cnt_pts = int(arcpy.GetCount_management(cp_lyr)[0])
    
    sum_viv_p = 0
    null_p = 0
    with arcpy.da.SearchCursor(cp_lyr, ["VIVIENDA"]) as cur_p:
        for (v,) in cur_p:
            if v is not None:
                sum_viv_p += int(v)
            else:
                null_p += 1
    print("  - Provincia %s: %d centros poblados, %d viviendas (Nulos: %d)" % (p_name, cnt_pts, sum_viv_p, null_p))
    arcpy.Delete_management(temp_p)

# 4. Crear tabla de suma exigida en Salida/d/tabla_suma_viviendas.dbf
tbl_suma = os.path.join(salida_d, "tabla_suma_viviendas.dbf")
if arcpy.Exists(tbl_suma):
    arcpy.Delete_management(tbl_suma)

arcpy.CreateTable_management(salida_d, "tabla_suma_viviendas.dbf")
arcpy.AddField_management(tbl_suma, "AMBITO", "TEXT", field_length=50)
arcpy.AddField_management(tbl_suma, "TOTAL_CP", "LONG")
arcpy.AddField_management(tbl_suma, "CP_CON_DAT", "LONG")
arcpy.AddField_management(tbl_suma, "CP_SIN_DAT", "LONG")
arcpy.AddField_management(tbl_suma, "TOTAL_VIV", "LONG")

with arcpy.da.InsertCursor(tbl_suma, ["AMBITO", "TOTAL_CP", "CP_CON_DAT", "CP_SIN_DAT", "TOTAL_VIV"]) as cur:
    cur.insertRow(("Caranavi y Larecaja", total_cp, cp_con_dato, cp_sin_dato, total_viviendas))

print("\n[OK] Tabla Salida/d/tabla_suma_viviendas.dbf generada exitosamente.")
arcpy.Delete_management(cp_lyr)

