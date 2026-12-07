# -*- coding: utf-8 -*-
"""
Lab 4.5 / Lab 5.5 - Mapa de Vulnerabilidad de Santa Cruz (Lab05_5)
Flujo de geoprocesamiento automatizado con ArcPy (ArcGIS Desktop 10.8):
  1. Map Algebra / Raster Calculator: corte_pobla_r + corte_vias_r + corte_infr_r -> Salida/vulne_scz
  2. Reclassify: 3,4,5 -> 1; 6,7,8 -> 2; 9,10,11 -> 3 -> Salida/vulnera_r
  3. Asignacion de etiquetas en la tabla de atributos (campo ETIQUETA) y simbologia
  4. Actualizacion del proyecto lab05_5.mxd con rutas relativas
  5. Empaquetado comprimido en Lab05_5.zip
"""

import os
import zipfile
import arcpy

arcpy.env.overwriteOutput = True

LAB_DIR = r"c:\Users\ldgd2\Documents\universidad\SIG\exam\lab\Lab05_5"
DATOS_DIR = os.path.join(LAB_DIR, "DatosScz")
SALIDA_DIR = os.path.join(LAB_DIR, "Salida")
MXD_PATH = os.path.join(LAB_DIR, "lab05_5.mxd")
ZIP_PATH = os.path.join(r"c:\Users\ldgd2\Documents\universidad\SIG\exam\lab", "Lab05_5.zip")

def run():
    if arcpy.CheckExtension("Spatial") == "Available":
        arcpy.CheckOutExtension("Spatial")
    else:
        raise RuntimeError("Extension Spatial Analyst no disponible.")

    if not os.path.exists(SALIDA_DIR):
        os.makedirs(SALIDA_DIR)

    r_pobla = arcpy.Raster(os.path.join(DATOS_DIR, "corte_pobla_r"))
    r_vias = arcpy.Raster(os.path.join(DATOS_DIR, "corte_vias_r"))
    r_infr = arcpy.Raster(os.path.join(DATOS_DIR, "corte_infr_r"))

    # 1. Raster Calculator / Map Algebra -> vulne_scz
    print("[1] Calculando vulne_scz = corte_pobla_r + corte_vias_r + corte_infr_r ...")
    vulne = r_pobla + r_vias + r_infr

    # Guardar tanto en formato GRID nativo como en TIFF para maxima compatibilidad
    out_vulne_tif = os.path.join(SALIDA_DIR, "vulne_scz.tif")
    out_vulne_grid = os.path.join(SALIDA_DIR, "vulne_scz")
    vulne.save(out_vulne_tif)
    vulne.save(out_vulne_grid)

    arcpy.BuildRasterAttributeTable_management(out_vulne_tif, "Overwrite")
    arcpy.BuildRasterAttributeTable_management(out_vulne_grid, "Overwrite")
    arcpy.CalculateStatistics_management(out_vulne_tif)
    arcpy.CalculateStatistics_management(out_vulne_grid)
    print("    vulne_scz generado con exito.")

    # 2. Reclassify -> vulnera_r
    # 3,4,5 -> 1 (Baja)
    # 6,7,8 -> 2 (Media)
    # 9,10,11 -> 3 (Alta)
    print("[2] Reclasificando a vulnera_r ...")
    remap = arcpy.sa.RemapRange([
        [3, 5, 1],
        [6, 8, 2],
        [9, 11, 3]
    ])
    vulnera_r = arcpy.sa.Reclassify(out_vulne_tif, "VALUE", remap, "NODATA")
    
    out_rec_tif = os.path.join(SALIDA_DIR, "vulnera_r.tif")
    out_rec_grid = os.path.join(SALIDA_DIR, "vulnera_r")
    vulnera_r.save(out_rec_tif)
    vulnera_r.save(out_rec_grid)

    arcpy.BuildRasterAttributeTable_management(out_rec_tif, "Overwrite")
    arcpy.BuildRasterAttributeTable_management(out_rec_grid, "Overwrite")
    arcpy.CalculateStatistics_management(out_rec_tif)
    arcpy.CalculateStatistics_management(out_rec_grid)

    # 3. Asignar etiquetas en el VAT de vulnera_r (ambos formatos)
    print("[3] Agregando etiquetas en VAT de vulnera_r ...")
    labels = {
        1: "1 Baja",
        2: "2 Media",
        3: "3 Alta"
    }

    for target in [out_rec_tif, out_rec_grid]:
        fnames = [f.name.upper() for f in arcpy.ListFields(target)]
        if "ETIQUETA" not in fnames:
            arcpy.AddField_management(target, "ETIQUETA", "TEXT", field_length=20)
        with arcpy.da.UpdateCursor(target, ["VALUE", "COUNT", "ETIQUETA"]) as cur:
            for row in cur:
                v = int(row[0])
                row[2] = labels.get(v, "")
                cur.updateRow(row)
                if target == out_rec_tif:
                    print("    VALUE=%d | COUNT=%d | ETIQUETA=%s" % (v, int(row[1]), row[2]))

    # 4. Actualizar lab05_5.mxd
    print("[4] Actualizando proyecto lab05_5.mxd ...")
    mxd = arcpy.mapping.MapDocument(MXD_PATH)
    mxd.relativePaths = True
    df = arcpy.mapping.ListDataFrames(mxd)[0]

    # Eliminar capas previas si ya existian
    for l in arcpy.mapping.ListLayers(mxd, "", df):
        if l.name in ["vulne_scz", "vulnera_r", "vulne_scz.tif", "vulnera_r.tif"]:
            arcpy.mapping.RemoveLayer(df, l)

    # Agregar vulne_scz y vulnera_r
    lyr_vulne = arcpy.mapping.Layer(out_vulne_tif)
    lyr_vulne.name = "vulne_scz"
    lyr_vulne.visible = False
    arcpy.mapping.AddLayer(df, lyr_vulne, "TOP")

    lyr_rec = arcpy.mapping.Layer(out_rec_tif)
    lyr_rec.name = "vulnera_r"
    lyr_rec.visible = True
    arcpy.mapping.AddLayer(df, lyr_rec, "TOP")

    mxd.save()
    del mxd
    print("    MXD guardado exitosamente con capas en Salida.")

    # 5. Comprimir a Lab05_5.zip
    print("[5] Empaquetando Lab05_5.zip (excluyendo *.lock) ...")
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
