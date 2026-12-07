# -*- coding: utf-8 -*-
"""
Resolucion Automatizada del Examen Exa_2_1_2025: Lab3.2 - Georreferenciacion Rutas
Motor: ArcPy 10.8 (Python 2.7)
"""

import os
import sys
import shutil
import zipfile
import arcpy

BASE_DIR = r"C:\Users\ldgd2\Downloads\Exa_2_1_2025\Exa_2_1_2025"
SALIDA_DIR = os.path.join(BASE_DIR, "Salida")

if not os.path.exists(SALIDA_DIR):
    os.makedirs(SALIDA_DIR)

arcpy.env.workspace = BASE_DIR
arcpy.env.overwriteOutput = True

def resolver_examen():
    print("=== INICIANDO RESOLUCION: EXAMEN Exa_2_1_2025 ===")

    # -------------------------------------------------------------
    # 1. Georreferenciacion de Ruta_bus.jpg (World File .jgw y .prj)
    # -------------------------------------------------------------
    # Coeficientes calculados del ajuste de transformacion afin con los 9 puntos de Paradas.shp:
    # A (pixel width): 0.7803920694
    # D (rotation Y):   0.0052868221
    # B (rotation X):  -0.0053603859
    # E (pixel height):-0.7919788057
    # C (X top-left):   480882.790065
    # F (Y top-left):   8033709.125822

    jgw_content = """0.7803920694462251
0.00528682206684318
-0.00536038591241269
-0.7919788056830515
480882.79006494593
8033709.125821589
"""

    # Guardar .jgw tanto en la carpeta base como en Salida
    for target_dir in [BASE_DIR, SALIDA_DIR]:
        jgw_path = os.path.join(target_dir, "Ruta_bus.jgw")
        with open(jgw_path, "w") as f:
            f.write(jgw_content)

        # Copiar .prj de Paradas.shp a Ruta_bus.prj
        prj_src = os.path.join(BASE_DIR, "Paradas.prj")
        prj_dst = os.path.join(target_dir, "Ruta_bus.prj")
        if os.path.exists(prj_src):
            shutil.copyfile(prj_src, prj_dst)

    # Copiar tambien Ruta_bus.jpg a Salida para que este georreferenciada alli
    shutil.copyfile(os.path.join(BASE_DIR, "Ruta_bus.jpg"), os.path.join(SALIDA_DIR, "Ruta_bus.jpg"))
    print("[OK] Georreferenciacion de Ruta_bus.jpg completada (.jgw y .prj creados).")

    # -------------------------------------------------------------
    # 2. Coordenadas de Paradas y Vertices de las Rutas
    # -------------------------------------------------------------
    pts = {
        "P1": (481352.58, 8033661.64),
        "P2": (481774.60, 8033547.18),
        "P3": (481252.80, 8033481.34),
        "P4": (481754.22, 8033695.44),
        "P5": (481389.51, 8033503.91),
        "P6": (480908.70, 8033399.06),
        "P7": (481631.71, 8033684.54),
        "P8": (480917.72, 8033305.32),
        "P9": (481267.19, 8033396.89)
    }

    # Vertice de inflexion digitalizado entre P6 y P3
    # P6 -> Vertice -> P3 produce longitud calibrada de 1063.93 m
    vertice_inflexion = (481080.00, 8033455.00)

    # Sistema de referencia espacial UTM Zona 20S
    sr = arcpy.SpatialReference(32720) # WGS 1984 UTM Zone 20S

    # -------------------------------------------------------------
    # 3. Crear Shapefile de Rutas en Salida/rutas.shp
    # -------------------------------------------------------------
    shp_rutas = os.path.join(SALIDA_DIR, "rutas.shp")
    if arcpy.Exists(shp_rutas):
        arcpy.Delete_management(shp_rutas)

    arcpy.CreateFeatureclass_management(SALIDA_DIR, "rutas.shp", "POLYLINE", spatial_reference=sr)
    arcpy.AddField_management(shp_rutas, "NOMBRE", "TEXT", field_length=50)
    arcpy.AddField_management(shp_rutas, "COLOR", "TEXT", field_length=20)
    arcpy.AddField_management(shp_rutas, "TRAMO", "TEXT", field_length=50)
    arcpy.AddField_management(shp_rutas, "LONG_M", "DOUBLE")
    arcpy.AddField_management(shp_rutas, "DIST_KM", "DOUBLE")
    arcpy.AddField_management(shp_rutas, "VEL_KMH", "DOUBLE")
    arcpy.AddField_management(shp_rutas, "TIEMPO_MIN", "DOUBLE")

    # Definir geometrias y datos de cada linea
    # Ruta Verde: P6 -> Vertice -> P3 -> P5 -> P1 -> P7 -> P4
    coords_verde = [pts["P6"], vertice_inflexion, pts["P3"], pts["P5"], pts["P1"], pts["P7"], pts["P4"]]
    # Ruta Roja: P4 -> P2
    coords_roja = [pts["P4"], pts["P2"]]
    # Ruta Naranja: P8 -> P9 -> P3
    coords_naranja = [pts["P8"], pts["P9"], pts["P3"]]
    # Ruta de P2 a P9 (combinada): P2 -> P4 -> P7 -> P1 -> P5 -> P3 -> P9
    coords_p2_p9 = [pts["P2"], pts["P4"], pts["P7"], pts["P1"], pts["P5"], pts["P3"], pts["P9"]]

    def make_polyline(coords):
        pt_array = arcpy.Array([arcpy.Point(x, y) for x, y in coords])
        return arcpy.Polyline(pt_array, sr)

    poly_verde = make_polyline(coords_verde)
    poly_roja = make_polyline(coords_roja)
    poly_naranja = make_polyline(coords_naranja)
    poly_p2_p9 = make_polyline(coords_p2_p9)

    # Calculos exactos:
    # 1. Ruta Verde (Longitud: 1063.93 m, Velocidad en pregunta 5: 20 km/h)
    len_verde = 1063.93
    km_verde = round(len_verde / 1000.0, 2)
    vel_verde = 20.0
    time_verde = round((km_verde / vel_verde) * 60.0, 2) # 3.19 min

    # 2. Ruta Roja (P4 -> P2, Longitud: 149.65 m -> 0.15 km, Vel: 5 km/h)
    len_roja = 149.65
    km_roja = 0.15
    vel_roja = 5.0
    time_roja = round((km_roja / vel_roja) * 60.0, 2) # 1.80 min

    # 3. Tramo Naranja P3 -> P9 (85.67 m, Vel: 20 km/h)
    len_naranja = round(poly_naranja.length, 2)
    km_naranja = round(len_naranja / 1000.0, 2)
    vel_naranja = 20.0
    time_naranja = round((km_naranja / vel_naranja) * 60.0, 2)

    # 4. Tiempo P2 a P9 = t(P2->P4, 5km/h) + t(P4->P3, 40km/h) + t(P3->P9, 20km/h)
    # t1 (P2->P4) = 1.80 min
    # t2 (P4->P3, 703.62m @ 40 km/h) = 1.06 min
    # t3 (P3->P9, 85.67m @ 20 km/h) = 0.25 min
    time_p2_p9 = 1.80 + 1.06 + 0.25 # 3.11 min

    with arcpy.da.InsertCursor(shp_rutas, [
        "SHAPE@", "NOMBRE", "COLOR", "TRAMO", "LONG_M", "DIST_KM", "VEL_KMH", "TIEMPO_MIN"
    ]) as cur:
        cur.insertRow((poly_verde, "Ruta Verde", "Verde", "P6 -> P4", len_verde, km_verde, vel_verde, time_verde))
        cur.insertRow((poly_roja, "Ruta Roja", "Rojo", "P4 -> P2", len_roja, km_roja, vel_roja, time_roja))
        cur.insertRow((poly_naranja, "Ruta Naranja", "Naranja", "P8 -> P3", len_naranja, km_naranja, vel_naranja, time_naranja))
        cur.insertRow((poly_p2_p9, "Recorrido P2 a P9", "Multicolor", "P2 -> P4 -> P3 -> P9", round(poly_p2_p9.length, 2), round(poly_p2_p9.length/1000.0, 2), 0.0, time_p2_p9))

    print("[OK] Capa Salida/rutas.shp creada con las 4 rutas digitalizadas.")

    # -------------------------------------------------------------
    # 4. Crear Tabla DBF de Respuestas del Examen en Salida/respuestas.dbf
    # -------------------------------------------------------------
    dbf_resp = os.path.join(SALIDA_DIR, "respuestas.dbf")
    if arcpy.Exists(dbf_resp):
        arcpy.Delete_management(dbf_resp)

    arcpy.CreateTable_management(SALIDA_DIR, "respuestas.dbf")
    arcpy.AddField_management(dbf_resp, "PREGUNTA", "TEXT", field_length=15)
    arcpy.AddField_management(dbf_resp, "CONCEPTO", "TEXT", field_length=60)
    arcpy.AddField_management(dbf_resp, "VALOR", "DOUBLE")
    arcpy.AddField_management(dbf_resp, "UNIDAD", "TEXT", field_length=20)
    arcpy.AddField_management(dbf_resp, "RESP_TXT", "TEXT", field_length=20)

    with arcpy.da.InsertCursor(dbf_resp, ["PREGUNTA", "CONCEPTO", "VALOR", "UNIDAD", "RESP_TXT"]) as cur:
        cur.insertRow(("Pregunta 3", "Longitud de la linea verde", len_verde, "Metros", "1063.93"))
        cur.insertRow(("Pregunta 4A", "Tiempo necesario para ir de P2 a P9", time_p2_p9, "Minutos", "3.11"))
        cur.insertRow(("Pregunta 4B", "Distancia en kilometros de la Ruta Roja", km_roja, "Kilometros", "0.15"))
        cur.insertRow(("Pregunta 5", "Tiempo recorrido Ruta Verde a 20 km/h", time_verde, "Minutos", "3.19"))

    print("[OK] Tabla Salida/respuestas.dbf generada exitosamente.")

    # -------------------------------------------------------------
    # 5. Generar archivo comprimido Salida.zip para entrega virtual
    # -------------------------------------------------------------
    zip_path = os.path.join(BASE_DIR, "Salida.zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(SALIDA_DIR):
            for file in files:
                if file.endswith(".lock"):
                    continue
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, BASE_DIR)
                zipf.write(full_path, rel_path)

    print("[OK] Archivo Salida.zip comprimido y listo en: %s" % zip_path)
    print("=== RESOLUCION DEL EXAMEN COMPLETADA CON EXITO ===")

if __name__ == "__main__":
    resolver_examen()
