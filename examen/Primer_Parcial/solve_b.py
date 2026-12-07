# -*- coding: utf-8 -*-
import os
import sys
import arcpy

data_dir = r"C:\Users\ldgd2\Downloads\Datos\Datos"
salida_b = os.path.join(data_dir, "Salida", "b")
if not os.path.exists(salida_b):
    os.makedirs(salida_b)

arcpy.env.workspace = data_dir
arcpy.env.overwriteOutput = True

# 1. Seleccion de los 3 municipios de Beni
muni_shp = os.path.join(data_dir, "limite_municipal_2004.shp")
where_beni = " \"CODSECCION\" IN ('080202', '080201', '080303') "
sel_muni = os.path.join(salida_b, "municipios_beni.shp")
arcpy.Select_analysis(muni_shp, sel_muni, where_beni)
print("[OK] Municipios seleccionados: %s" % arcpy.GetCount_management(sel_muni)[0])

# Disolver los 3 municipios para evitar duplicados en limites entre ellos
mask_muni = os.path.join(salida_b, "municipios_disueltos.shp")
arcpy.Dissolve_management(sel_muni, mask_muni)

# 2. Recorte de Rio_Mayores
rios_shp = os.path.join(data_dir, "Rio_Mayores.shp")
rios_clip = os.path.join(salida_b, "rios_mayores_clip.shp")
arcpy.Clip_analysis(rios_shp, mask_muni, rios_clip)
print("[OK] Rios recortados: %s poligonos" % arcpy.GetCount_management(rios_clip)[0])

# Disolver rios recortados para asegurar que no haya solapamiento entre poligonos de rios
rios_dissolve = os.path.join(salida_b, "rios_mayores_dissolve.shp")
arcpy.Dissolve_management(rios_clip, rios_dissolve)

# 3. Calculos bajo UTM Zona 20S
sr_utm20s = arcpy.SpatialReference(32720) # WGS 1984 UTM Zone 20S
rios_utm20s = os.path.join(salida_b, "rios_mayores_utm20s.shp")
arcpy.Project_management(rios_dissolve, rios_utm20s, sr_utm20s)

# Agregar campo AREA_KM2
arcpy.AddField_management(rios_utm20s, "AREA_KM2", "DOUBLE")
arcpy.AddField_management(rios_utm20s, "AREA_M2", "DOUBLE")

area_m2_utm20s = 0.0
with arcpy.da.UpdateCursor(rios_utm20s, ["AREA_KM2", "AREA_M2", "SHAPE@AREA"]) as cur:
    for row in cur:
        a_m2 = float(row[2])
        a_km2 = a_m2 / 1000000.0
        row[0] = round(a_km2, 2)
        row[1] = round(a_m2, 2)
        cur.updateRow(row)
        area_m2_utm20s += a_m2

area_km2_utm20s = area_m2_utm20s / 1000000.0

# 4. Calculos bajo UTM Zona 19S
sr_utm19s = arcpy.SpatialReference(32719)
rios_utm19s = os.path.join(salida_b, "rios_mayores_utm19s.shp")
arcpy.Project_management(rios_dissolve, rios_utm19s, sr_utm19s)
area_m2_utm19s = 0.0
with arcpy.da.SearchCursor(rios_utm19s, ["SHAPE@AREA"]) as cur:
    for (a,) in cur:
        area_m2_utm19s += a
area_km2_utm19s = area_m2_utm19s / 1000000.0

# 5. Geodesic Area
area_km2_geo = 0.0
with arcpy.da.SearchCursor(rios_dissolve, ["SHAPE@"]) as cur:
    for (geom,) in cur:
        area_km2_geo += geom.getArea("GEODESIC", "SQUAREKILOMETERS")

# 6. Clip directo sin disolver (sumatoria de entidades)
rios_clip_utm = os.path.join(salida_b, "rios_clip_direct_utm20s.shp")
arcpy.Project_management(rios_clip, rios_clip_utm, sr_utm20s)
area_clip_dir = 0.0
with arcpy.da.SearchCursor(rios_clip_utm, ["SHAPE@AREA"]) as cur:
    for (a,) in cur:
        area_clip_dir += a
area_km2_clip_dir = area_clip_dir / 1000000.0

print("=== RESULTADOS SUPERFICIE RIOS MAYORES (km2) ===")
print("UTM Zone 20S (Oficial): %.2f km2 | Exacto: %f" % (area_km2_utm20s, area_km2_utm20s))
print("UTM Zone 19S:           %.2f km2 | Exacto: %f" % (area_km2_utm19s, area_km2_utm19s))
print("Geodesic (WGS84):       %.2f km2 | Exacto: %f" % (area_km2_geo, area_km2_geo))
print("Clip Directo (UTM 20S): %.2f km2 | Exacto: %f" % (area_km2_clip_dir, area_km2_clip_dir))

# 7. Crear tabla de areas exigida en Salida/b/tabla_areas.dbf
tbl_areas = os.path.join(salida_b, "tabla_areas.dbf")
if arcpy.Exists(tbl_areas):
    arcpy.Delete_management(tbl_areas)

arcpy.CreateTable_management(salida_b, "tabla_areas.dbf")
arcpy.AddField_management(tbl_areas, "CONCEPTO", "TEXT", field_length=60)
arcpy.AddField_management(tbl_areas, "AREA_KM2", "DOUBLE")
arcpy.AddField_management(tbl_areas, "AREA_M2", "DOUBLE")

with arcpy.da.InsertCursor(tbl_areas, ["CONCEPTO", "AREA_KM2", "AREA_M2"]) as cur:
    cur.insertRow(("Rios Mayores en Guayaramerin, Riberalta y Santa Rosa", round(area_km2_utm20s, 2), round(area_m2_utm20s, 2)))

print("[OK] Tabla Salida/b/tabla_areas.dbf generada exitosamente.")

