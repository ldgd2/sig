# -*- coding: utf-8 -*-
"""
Lab 4.4 - Geoprocesamiento Raster (Lab05_4)
Automatizacion completa en Python 2.7 / ArcPy (ArcGIS Desktop 10.8):
  1. Project Raster -> Salida/dem_scz_UTm20S.tif (WGS 1984 UTM Zone 20S, 30x30 m)
  2. Extract by Mask -> Salida/corte_dem.tif (Mascara: area_estudio.shp)
  3. Reclassify -> Salida/corte_dem_r.tif (Valores 7, 5, 3, 1)
  4. Etiquetado en Raster Attribute Table (campo ETIQUETA) y actualizacion de lab05_4.mxd
  5. Empaquetado limpio de Lab05_4.zip (sin archivos *.lock)
"""

import os
import zipfile
import arcpy

arcpy.env.overwriteOutput = True

BASE_DIR = r"c:\Users\ldgd2\Documents\universidad\SIG\exam\lab\lab4.4"
LAB_DIR = os.path.join(BASE_DIR, "Lab05_4")
DATOS_DIR = os.path.join(LAB_DIR, "DatosScz")
SALIDA_DIR = os.path.join(LAB_DIR, "Salida")
MXD_PATH = os.path.join(LAB_DIR, "lab05_4.mxd")
ZIP_PATH = os.path.join(BASE_DIR, "Lab05_4.zip")

def check_licenses():
    if arcpy.CheckExtension("Spatial") == "Available":
        arcpy.CheckOutExtension("Spatial")
    else:
        raise RuntimeError("La extension Spatial Analyst no esta disponible.")

def run_geoprocessing():
    check_licenses()
    if not os.path.exists(SALIDA_DIR):
        os.makedirs(SALIDA_DIR)

    dem_in = os.path.join(DATOS_DIR, "dem_scz")
    mask_shp = os.path.join(DATOS_DIR, "area_estudio.shp")

    # 1. Definir Proyeccion / Project Raster a WGS84 UTM 20S (EPSG: 32720) con celdas 30x30 m
    # Nota: Se usa .tif porque 'dem_scz_UTm20S' tiene 14 caracteres y Esri GRID admite max. 13.
    dem_proj = os.path.join(SALIDA_DIR, "dem_scz_UTm20S.tif")
    sr_utm20s = arcpy.SpatialReference(32720)
    print("[1] Project Raster -> dem_scz_UTm20S.tif ...")
    arcpy.ProjectRaster_management(
        in_raster=dem_in,
        out_raster=dem_proj,
        out_coor_system=sr_utm20s,
        resampling_type="NEAREST",
        cell_size="30 30"
    )
    arcpy.CalculateStatistics_management(dem_proj)

    # 2. Extract By Mask usando area_estudio.shp -> corte_dem.tif
    corte_dem = os.path.join(SALIDA_DIR, "corte_dem.tif")
    print("[2] Extract By Mask -> corte_dem.tif ...")
    ext_out = arcpy.sa.ExtractByMask(dem_proj, mask_shp)
    ext_out.save(corte_dem)
    arcpy.CalculateStatistics_management(corte_dem)

    # 3. Reclassify -> corte_dem_r.tif
    # Criterios: 365-400 -> 7, 401-440 -> 5, 441-470 -> 3, 471-496 (ext. hasta max 498) -> 1
    corte_dem_r = os.path.join(SALIDA_DIR, "corte_dem_r.tif")
    print("[3] Reclassify -> corte_dem_r.tif ...")
    remap = arcpy.sa.RemapRange([
        [365, 400, 7],
        [401, 440, 5],
        [441, 470, 3],
        [471, 498, 1]
    ])
    rec_out = arcpy.sa.Reclassify(corte_dem, "VALUE", remap, "NODATA")
    rec_out.save(corte_dem_r)
    arcpy.BuildRasterAttributeTable_management(corte_dem_r, "Overwrite")
    arcpy.CalculateStatistics_management(corte_dem_r)

    # 4. Agregar campo ETIQUETA en la tabla de atributos del raster (VAT)
    print("[4] Agregando campo ETIQUETA en VAT de corte_dem_r.tif ...")
    fields = [f.name.upper() for f in arcpy.ListFields(corte_dem_r)]
    if "ETIQUETA" not in fields:
        arcpy.AddField_management(corte_dem_r, "ETIQUETA", "TEXT", field_length=30)

    labels_map = {
        1: "365 a 400 msnm",
        3: "401 a 440 msnm",
        5: "441 a 470 msnm",
        7: "471 a 496 msnm"
    }
    with arcpy.da.UpdateCursor(corte_dem_r, ["VALUE", "COUNT", "ETIQUETA"]) as cur:
        for row in cur:
            val = int(row[0])
            row[2] = labels_map.get(val, "")
            cur.updateRow(row)
            print("    VALUE=%d | COUNT=%d | ETIQUETA=%s" % (val, int(row[1]), row[2]))

    # 5. Actualizar proyecto lab05_4.mxd agregando las capas de Salida/ sin duplicados
    print("[5] Actualizando proyecto lab05_4.mxd ...")
    mxd = arcpy.mapping.MapDocument(MXD_PATH)
    mxd.relativePaths = True
    df = arcpy.mapping.ListDataFrames(mxd)[0]
    df.spatialReference = sr_utm20s

    existing_names = [l.name for l in arcpy.mapping.ListLayers(mxd, "", df)]
    for target_name in ["dem_scz_UTm20S.tif", "corte_dem.tif", "corte_dem_r.tif",
                        "dem_scz_UTm20S", "corte_dem", "corte_dem_r"]:
        for lyr in arcpy.mapping.ListLayers(mxd, target_name, df):
            arcpy.mapping.RemoveLayer(df, lyr)

    for fname, vis in [("dem_scz_UTm20S.tif", False), ("corte_dem.tif", False), ("corte_dem_r.tif", True)]:
        lyr = arcpy.mapping.Layer(os.path.join(SALIDA_DIR, fname))
        lyr.visible = vis
        arcpy.mapping.AddLayer(df, lyr, "TOP")

    # Encuadrar vista sobre el area de estudio / corte_dem_r
    top_lyr = arcpy.mapping.ListLayers(mxd, "corte_dem_r.tif", df)[0]
    df.extent = top_lyr.getExtent()
    mxd.save()
    del mxd
    print("    MXD actualizado con rutas relativas y capas de Salida.")

def package_zip():
    print("[6] Comprimiendo proyecto Lab05_4 en %s (excluyendo *.lock) ..." % ZIP_PATH)
    if os.path.exists(ZIP_PATH):
        os.remove(ZIP_PATH)
    count = 0
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(LAB_DIR):
            for fname in files:
                if fname.lower().endswith(".lock"):
                    continue
                full_path = os.path.join(root, fname)
                rel_path = os.path.relpath(full_path, BASE_DIR)
                zf.write(full_path, rel_path)
                count += 1
    print("    ZIP generado exitosamente con %d archivos." % count)

if __name__ == "__main__":
    run_geoprocessing()
    package_zip()
    print("=== PROCESO COMPLETADO ===")
