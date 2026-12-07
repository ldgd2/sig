# -*- coding: utf-8 -*-
"""
Resolucion Examen Primer Parcial - Pregunta a.1: Municipio Rafamigue
"""

import os
import sys
import arcpy

BASE_DIR = r"C:\Users\ldgd2\Downloads\Datos\Datos"
SALIDA_DIR = os.path.join(BASE_DIR, "Salida")

if not os.path.exists(SALIDA_DIR):
    os.makedirs(SALIDA_DIR)

arcpy.env.workspace = BASE_DIR
arcpy.env.overwriteOutput = True

def resolver_a1():
    print("=== RESOLVIENDO PREGUNTA a.1: MUNICIPIO RAFAMIGUE ===")
    
    muni_shp = os.path.join(BASE_DIR, "limite_municipal_2004.shp")
    # Codigos INE: San Miguel de Velasco (070302), San Rafael (070303)
    where_clause = " \"CODSECCION\" IN ('070302', '070303') "

    # 1. Seleccionar ambos municipios
    sel_shp = os.path.join(SALIDA_DIR, "seleccion_municipios.shp")
    arcpy.Select_analysis(muni_shp, sel_shp, where_clause)
    print("[OK] Seleccionados los 2 municipios de Santa Cruz (Velasco).")

    # 2. Proyectar al sistema oficial de Santa Cruz: WGS 1984 UTM Zone 20S (EPSG: 32720)
    sr_utm20s = arcpy.SpatialReference(32720)
    sel_utm = os.path.join(SALIDA_DIR, "seleccion_municipios_utm20s.shp")
    arcpy.Project_management(sel_shp, sel_utm, sr_utm20s)
    print("[OK] Municipios proyectados a WGS 1984 UTM Zone 20S.")

    # 3. Disolver (Dissolve) en el nuevo municipio 'Rafamigue'
    rafamigue_shp = os.path.join(SALIDA_DIR, "rafamigue.shp")
    arcpy.Dissolve_management(sel_utm, rafamigue_shp)

    # 4. Agregar campos y calcular Perimetro y Superficie
    arcpy.AddField_management(rafamigue_shp, "NOM_MUN", "TEXT", field_length=50)
    arcpy.AddField_management(rafamigue_shp, "PERIM_M", "DOUBLE")
    arcpy.AddField_management(rafamigue_shp, "AREA_HA", "DOUBLE")

    perim_m = 0.0
    area_ha = 0.0

    with arcpy.da.UpdateCursor(rafamigue_shp, ["NOM_MUN", "PERIM_M", "AREA_HA", "SHAPE@LENGTH", "SHAPE@AREA"]) as cur:
        for row in cur:
            row[0] = "Rafamigue"
            perim_m = round(float(row[3]), 2)
            area_m2 = float(row[4])
            area_ha = round(area_m2 / 10000.0, 2)
            row[1] = perim_m
            row[2] = area_ha
            cur.updateRow(row)

    print("[OK] Municipio Rafamigue creado:")
    print("     - Perimetro: %.2f m" % perim_m)
    print("     - Superficie: %.2f ha" % area_ha)

    # 5. Generar tabla DBF con las mediciones
    tbl_med = os.path.join(SALIDA_DIR, "mediciones_rafamigue.dbf")
    if arcpy.Exists(tbl_med):
        arcpy.Delete_management(tbl_med)

    arcpy.CreateTable_management(SALIDA_DIR, "mediciones_rafamigue.dbf")
    arcpy.AddField_management(tbl_med, "MUNICIPIO", "TEXT", field_length=50)
    arcpy.AddField_management(tbl_med, "PERIM_M", "DOUBLE")
    arcpy.AddField_management(tbl_med, "AREA_HA", "DOUBLE")

    with arcpy.da.InsertCursor(tbl_med, ["MUNICIPIO", "PERIM_M", "AREA_HA"]) as cur:
        cur.insertRow(("Rafamigue", perim_m, area_ha))

    print("[OK] Tabla mediciones_rafamigue.dbf generada en /Salida.")
    print("=== FIN a.1 ===")

if __name__ == "__main__":
    resolver_a1()

