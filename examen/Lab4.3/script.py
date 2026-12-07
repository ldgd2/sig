# -*- coding: utf-8 -*-
"""
Lab 4.3 - Geoprocesamiento Raster de Densidad Poblacional (Lab05_3)
Flujo de geoprocesamiento automatizado con ArcPy (ArcGIS Desktop 10.8):
  1. Polygon to Raster: scz_pobla_proj.shp (campo Densidad, 30x30 m) -> Salida/scz_pobla
  2. Reclassify: 0->NODATA, 1-2->1, 3-4->2, 5->3, 6->4 -> Salida/scz_pobla_r
  3. Extract by Mask: scz_pobla_r con area_estudio.shp -> Salida/corte_pobla_r
  4. Asignacion de campo ETIQUETA en la tabla de atributos (VAT):
     - 1 -> Densidad Baja
     - 2 -> Densidad Media
     - 3 -> Densidad Media Alta
     - 4 -> Densidad Alta
  5. Actualizacion del proyecto lab05_3.mxd con rutas relativas
  6. Empaquetado comprimido en Lab05_3.zip
"""

import os
import zipfile
import arcpy

arcpy.env.overwriteOutput = True

LAB_DIR = r"c:\Users\ldgd2\Documents\universidad\SIG\exam\lab\Lab05_3"
DATOS_DIR = os.path.join(LAB_DIR, "DatosScz")
SALIDA_DIR = os.path.join(LAB_DIR, "Salida")
MXD_PATH = os.path.join(LAB_DIR, "lab05_3.mxd")
ZIP_PATH = os.path.join(r"c:\Users\ldgd2\Documents\universidad\SIG\exam\lab", "Lab05_3.zip")

def run():
    if arcpy.CheckExtension("Spatial") == "Available":
        arcpy.CheckOutExtension("Spatial")
    else:
        raise RuntimeError("Extension Spatial Analyst no disponible.")

    if not os.path.exists(SALIDA_DIR):
        os.makedirs(SALIDA_DIR)

    in_shp = os.path.join(DATOS_DIR, "scz_pobla_proj.shp")
    mask_shp = os.path.join(DATOS_DIR, "area_estudio.shp")

    # 1. Polygon to Raster -> scz_pobla (formato GRID y GeoTIFF)
    print("[1] Polygon to Raster -> scz_pobla (30x30 m, campo Densidad) ...")
    out_pobla_tif = os.path.join(SALIDA_DIR, "scz_pobla.tif")
    out_pobla_grid = os.path.join(SALIDA_DIR, "scz_pobla")
    arcpy.PolygonToRaster_conversion(in_shp, "Densidad", out_pobla_tif, cellsize=30)
    arcpy.PolygonToRaster_conversion(in_shp, "Densidad", out_pobla_grid, cellsize=30)
    arcpy.BuildRasterAttributeTable_management(out_pobla_tif, "Overwrite")
    arcpy.BuildRasterAttributeTable_management(out_pobla_grid, "Overwrite")
    arcpy.CalculateStatistics_management(out_pobla_tif)
    arcpy.CalculateStatistics_management(out_pobla_grid)
    print("    scz_pobla generado.")

    # 2. Reclassify -> scz_pobla_r
    print("[2] Reclassify -> scz_pobla_r ...")
    remap = arcpy.sa.RemapRange([
        [0, 0, "NODATA"],
        [1, 2, 1],
        [3, 4, 2],
        [5, 5, 3],
        [6, 6, 4]
    ])
    rec = arcpy.sa.Reclassify(out_pobla_tif, "VALUE", remap, "NODATA")
    out_rec_tif = os.path.join(SALIDA_DIR, "scz_pobla_r.tif")
    out_rec_grid = os.path.join(SALIDA_DIR, "scz_pobla_r")
    rec.save(out_rec_tif)
    rec.save(out_rec_grid)
    arcpy.BuildRasterAttributeTable_management(out_rec_tif, "Overwrite")
    arcpy.BuildRasterAttributeTable_management(out_rec_grid, "Overwrite")
    arcpy.CalculateStatistics_management(out_rec_tif)
    arcpy.CalculateStatistics_management(out_rec_grid)
    print("    scz_pobla_r generado.")

    # 3. Extract by Mask -> corte_pobla_r
    print("[3] Extract by Mask -> corte_pobla_r (mascara: area_estudio.shp) ...")
    corte = arcpy.sa.ExtractByMask(out_rec_tif, mask_shp)
    out_corte_tif = os.path.join(SALIDA_DIR, "corte_pobla_r.tif")
    out_corte_grid = os.path.join(SALIDA_DIR, "corte_pobla_r")
    corte.save(out_corte_tif)
    corte.save(out_corte_grid)
    arcpy.BuildRasterAttributeTable_management(out_corte_tif, "Overwrite")
    arcpy.BuildRasterAttributeTable_management(out_corte_grid, "Overwrite")
    arcpy.CalculateStatistics_management(out_corte_tif)
    arcpy.CalculateStatistics_management(out_corte_grid)
    print("    corte_pobla_r generado.")

    # 4. Asignar etiquetas en VAT de corte_pobla_r
    print("[4] Asignando campo ETIQUETA en VAT ...")
    labels = {
        1: "Densidad Baja",
        2: "Densidad Media",
        3: "Densidad Media Alta",
        4: "Densidad Alta"
    }

    for target in [out_corte_tif, out_corte_grid]:
        fnames = [f.name.upper() for f in arcpy.ListFields(target)]
        if "ETIQUETA" not in fnames:
            arcpy.AddField_management(target, "ETIQUETA", "TEXT", field_length=30)
        with arcpy.da.UpdateCursor(target, ["VALUE", "COUNT", "ETIQUETA"]) as cur:
            for row in cur:
                v = int(row[0])
                row[2] = labels.get(v, "")
                cur.updateRow(row)
                if target == out_corte_tif:
                    print("    VALUE=%d | COUNT=%d | ETIQUETA=%s" % (v, int(row[1]), row[2]))

    # 5. Actualizar lab05_3.mxd
    print("[5] Actualizando lab05_3.mxd ...")
    mxd = arcpy.mapping.MapDocument(MXD_PATH)
    mxd.relativePaths = True
    df = arcpy.mapping.ListDataFrames(mxd)[0]

    for lyr_name in ["scz_pobla", "scz_pobla_r", "corte_pobla_r",
                     "scz_pobla.tif", "scz_pobla_r.tif", "corte_pobla_r.tif"]:
        for l in arcpy.mapping.ListLayers(mxd, lyr_name, df):
            arcpy.mapping.RemoveLayer(df, l)

    # Añadir capas resultantes
    for fname, vis in [("scz_pobla.tif", False), ("scz_pobla_r.tif", False), ("corte_pobla_r.tif", True)]:
        lyr = arcpy.mapping.Layer(os.path.join(SALIDA_DIR, fname))
        lyr.visible = vis
        arcpy.mapping.AddLayer(df, lyr, "TOP")

    top_lyr = arcpy.mapping.ListLayers(mxd, "corte_pobla_r.tif", df)[0]
    df.extent = top_lyr.getExtent()
    mxd.save()
    del mxd
    print("    MXD actualizado y guardado.")

    # 6. Comprimir a Lab05_3.zip
    print("[6] Empaquetando Lab05_3.zip (excluyendo *.lock) ...")
    if os.path.exists(ZIP_PATH):
        os.remove(ZIP_PATH)
    count = 0
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(LAB_DIR):
            for fname in files:
                if fname.lower().endswith(".lock"):
                    continue
                full = os.path.join(root, fname)
                rel = os.path.relpath(full, os.path.dirname(LAB_DIR))
                zf.write(full, rel)
                count += 1
    print("    ZIP generado con %d archivos en: %s" % (count, ZIP_PATH))

if __name__ == "__main__":
    run()
