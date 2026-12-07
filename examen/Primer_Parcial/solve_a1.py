# -*- coding: utf-8 -*-
import os
import sys
import arcpy

data_dir = r"C:\Users\ldgd2\Downloads\Datos\Datos"
salida_dir = os.path.join(data_dir, "Salida")
if not os.path.exists(salida_dir):
    os.makedirs(salida_dir)

arcpy.env.workspace = data_dir
arcpy.env.overwriteOutput = True

muni_shp = os.path.join(data_dir, "limite_municipal_2004.shp")
where_clause = " \"CODSECCION\" IN ('070302', '070303') "

# 1. Original attribute table values
tot_orig_ha = 0.0
with arcpy.da.SearchCursor(muni_shp, ["NOM_MUN", "HECTARES", "Shape_Leng", "Shape_Area"], where_clause) as cur:
    for n, h, sl, sa in cur:
        print("Original %s: HECTARES=%s, Shape_Leng=%s, Shape_Area=%s" % (n, h, sl, sa))
        tot_orig_ha += float(h)
print("Suma de HECTARES original: %.2f ha" % tot_orig_ha)

# 2. Project -> Dissolve (UTM 20S)
sr_utm20s = arcpy.SpatialReference(32720) # WGS 1984 UTM Zone 20S
sel_shp = os.path.join(salida_dir, "seleccion_municipios.shp")
arcpy.Select_analysis(muni_shp, sel_shp, where_clause)

sel_utm = os.path.join(salida_dir, "seleccion_municipios_utm20s.shp")
arcpy.Project_management(sel_shp, sel_utm, sr_utm20s)

rafamigue_shp = os.path.join(salida_dir, "rafamigue.shp")
arcpy.Dissolve_management(sel_utm, rafamigue_shp)

# Campos requeridos
arcpy.AddField_management(rafamigue_shp, "NOM_MUN", "TEXT", field_length=50)
arcpy.AddField_management(rafamigue_shp, "PERIM_M", "DOUBLE")
arcpy.AddField_management(rafamigue_shp, "AREA_HA", "DOUBLE")

with arcpy.da.UpdateCursor(rafamigue_shp, ["NOM_MUN", "PERIM_M", "AREA_HA", "SHAPE@LENGTH", "SHAPE@AREA"]) as cur:
    for row in cur:
        row[0] = "Rafamigue"
        perim_m = float(row[3])
        area_m2 = float(row[4])
        area_ha = area_m2 / 10000.0
        row[1] = round(perim_m, 2)
        row[2] = round(area_ha, 2)
        cur.updateRow(row)
        print("=== RAFAMIGUE (UTM 20S) ===")
        print("Perimetro (m): %.2f" % perim_m)
        print("Superficie (ha): %.2f" % area_ha)

# 3. Guardar tabla de mediciones DBF requerida
tbl_med = os.path.join(salida_dir, "mediciones_rafamigue.dbf")
if arcpy.Exists(tbl_med):
    arcpy.Delete_management(tbl_med)

arcpy.CreateTable_management(salida_dir, "mediciones_rafamigue.dbf")
arcpy.AddField_management(tbl_med, "MUNICIPIO", "TEXT", field_length=50)
arcpy.AddField_management(tbl_med, "PERIM_M", "DOUBLE")
arcpy.AddField_management(tbl_med, "AREA_HA", "DOUBLE")

with arcpy.da.InsertCursor(tbl_med, ["MUNICIPIO", "PERIM_M", "AREA_HA"]) as cur:
    cur.insertRow(("Rafamigue", round(perim_m, 2), round(area_ha, 2)))

print("[OK] Tabla mediciones_rafamigue.dbf creada.")
