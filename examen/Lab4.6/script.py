# -*- coding: utf-8 -*-
"""
Lab 4.6 - Edicion y Geoprocesamiento (prac01)
Automatizacion completa en Python 2.7 / ArcPy (ArcGIS Desktop 10.8):
  a) Via mas corta (distancia en metros) usando vias.shp -> Salida
  b) Via mas rapida (tiempo en minutos segun revestimiento) usando viasxreves.shp -> Salida
  c) Actualizacion de prac01.mxd con rutas relativas
  d) Empaquetado limpio de prac01.zip (excluyendo *.lock)
"""

import os
import json
import zipfile
import arcpy

arcpy.env.overwriteOutput = True

BASE_DIR = r"c:\Users\ldgd2\Documents\universidad\SIG\exam\lab\lab4.6"
PRAC_DIR = os.path.join(BASE_DIR, "prac01")
SALIDA_DIR = os.path.join(PRAC_DIR, "salida")
MXD_PATH = os.path.join(PRAC_DIR, "prac01.mxd")
ZIP_PATH = os.path.join(BASE_DIR, "prac01.zip")
SCRATCH_JSON = r"C:\Users\ldgd2\.gemini\antigravity\brain\57b01ae5-57b9-49cb-ba92-1f07b286dce1\scratch\lab4_6_geom.json"

VELOCIDADES = {
    "ripio": 20.0,
    "loseta": 40.0,
    "asfalto": 60.0
}

def run_lab():
    if not os.path.exists(SALIDA_DIR):
        os.makedirs(SALIDA_DIR)

    arcpy.env.workspace = PRAC_DIR
    puntos_shp = os.path.join(PRAC_DIR, "puntos.shp")
    vias_shp = os.path.join(PRAC_DIR, "vias.shp")
    viasxreves_shp = os.path.join(PRAC_DIR, "viasxreves.shp")

    # =========================================================================
    # INCISO A: VIA MAS CORTA Y DISTANCIA EN METROS (vias.shp)
    # =========================================================================
    print("[A] Procesando vias.shp -> salida/vias_dist.shp ...")
    vias_dist = os.path.join(SALIDA_DIR, "vias_dist.shp")
    arcpy.CopyFeatures_management(vias_shp, vias_dist)
    arcpy.AddField_management(vias_dist, "DIST_M", "DOUBLE")
    arcpy.AddField_management(vias_dist, "DIST_KM", "DOUBLE")

    with arcpy.da.UpdateCursor(vias_dist, ["SHAPE@LENGTH", "DIST_M", "DIST_KM"]) as cur:
        for row in cur:
            d_m = float(row[0])
            row[1] = round(d_m, 4)
            row[2] = round(d_m / 1000.0, 6)
            cur.updateRow(row)

    # Summarize (Summary Statistics) por campo 'via' -> tabla_distancias.dbf
    tbl_dist = os.path.join(SALIDA_DIR, "tabla_distancias.dbf")
    arcpy.Statistics_analysis(
        vias_dist,
        tbl_dist,
        [["DIST_M", "SUM"], ["DIST_KM", "SUM"]],
        "via"
    )

    # Dissolve por 'via' sumando distancia -> vias_disueltas.shp
    vias_diss = os.path.join(SALIDA_DIR, "vias_disueltas.shp")
    arcpy.Dissolve_management(
        vias_dist,
        vias_diss,
        "via",
        [["DIST_M", "SUM"], ["DIST_KM", "SUM"]]
    )

    print("\n--- RESUMEN DISTANCIAS POR VIA (Inciso a) ---")
    dist_results = []
    with arcpy.da.SearchCursor(tbl_dist, ["via", "FREQUENCY", "SUM_DIST_M", "SUM_DIST_K"]) as cur:
        for via, freq, dm, dkm in cur:
            dist_results.append((via, int(freq), float(dm), float(dkm)))
            print("  Via %s | Tramos=%d | Distancia=%.2f m (exacto: %.4f m | %.6f km)" % (
                via, freq, dm, dm, dkm
            ))
    dist_results.sort(key=lambda x: x[2])
    best_dist_via = dist_results[0]
    print(">> VIA MAS CORTA: Via %s = %.2f m (exacto: %.4f m)" % (best_dist_via[0], best_dist_via[2], best_dist_via[2]))

    # Seleccionar la via mas corta -> via_mas_corta.shp
    via_corta_shp = os.path.join(SALIDA_DIR, "via_mas_corta.shp")
    arcpy.Select_analysis(vias_diss, via_corta_shp, "\"via\" = '%s'" % best_dist_via[0])

    # =========================================================================
    # INCISO B: VIA MAS RAPIDA Y TIEMPO EN MINUTOS (viasxreves.shp)
    # =========================================================================
    print("\n[B] Procesando viasxreves.shp -> salida/viasxreves_tiemp.shp ...")
    vias_tiemp = os.path.join(SALIDA_DIR, "viasxreves_tiemp.shp")
    arcpy.CopyFeatures_management(viasxreves_shp, vias_tiemp)
    arcpy.AddField_management(vias_tiemp, "DIST_M", "DOUBLE")
    arcpy.AddField_management(vias_tiemp, "DIST_KM", "DOUBLE")
    arcpy.AddField_management(vias_tiemp, "VEL_KMH", "DOUBLE")
    arcpy.AddField_management(vias_tiemp, "TIEM_HR", "DOUBLE")
    arcpy.AddField_management(vias_tiemp, "TIEM_MIN", "DOUBLE")

    tramos_info = []
    with arcpy.da.UpdateCursor(
        vias_tiemp,
        ["FID", "via", "revestimie", "SHAPE@LENGTH", "DIST_M", "DIST_KM", "VEL_KMH", "TIEM_HR", "TIEM_MIN"]
    ) as cur:
        for row in cur:
            fid = int(row[0])
            via = str(row[1]).strip()
            rev = str(row[2]).strip().lower()
            d_m = float(row[3])
            d_km = d_m / 1000.0
            vel = VELOCIDADES[rev]
            t_hr = d_km / vel
            t_min = t_hr * 60.0

            row[4] = round(d_m, 4)
            row[5] = round(d_km, 6)
            row[6] = vel
            row[7] = round(t_hr, 6)
            row[8] = round(t_min, 4)
            cur.updateRow(row)

            tramos_info.append({
                "fid": fid, "via": via, "rev": rev,
                "dist_m": d_m, "vel": vel, "t_hr": t_hr, "t_min": t_min
            })

    # Summarize (Summary Statistics) por 'via' -> tabla_tiempos.dbf
    tbl_tiemp = os.path.join(SALIDA_DIR, "tabla_tiempos.dbf")
    arcpy.Statistics_analysis(
        vias_tiemp,
        tbl_tiemp,
        [["DIST_M", "SUM"], ["DIST_KM", "SUM"], ["TIEM_HR", "SUM"], ["TIEM_MIN", "SUM"]],
        "via"
    )

    # Dissolve por 'via' sumando distancia y tiempo -> vias_tiempo_total.shp
    vias_t_diss = os.path.join(SALIDA_DIR, "vias_tiempo_total.shp")
    arcpy.Dissolve_management(
        vias_tiemp,
        vias_t_diss,
        "via",
        [["DIST_M", "SUM"], ["TIEM_HR", "SUM"], ["TIEM_MIN", "SUM"]]
    )

    print("\n--- RESUMEN TIEMPOS POR VIA (Inciso b) ---")
    # Verificar nombres reales de campos generados por Statistics_analysis (DBF limita a 10 chars)
    t_fields = [f.name for f in arcpy.ListFields(tbl_tiemp)]
    print("  Campos tabla_tiempos.dbf:", t_fields)

    tiemp_results = []
    with arcpy.da.SearchCursor(tbl_tiemp, ["via", "FREQUENCY", "SUM_DIST_M", "SUM_TIEM_H", "SUM_TIEM_M"]) as cur:
        for via, freq, dm, thr, tmin in cur:
            tiemp_results.append((via, int(freq), float(dm), float(thr), float(tmin)))
            print("  Via %s | Tramos=%d | Dist=%.2f m | Tiempo=%.2f min (exacto: %.4f min | %.6f h)" % (
                via, freq, dm, tmin, tmin, thr
            ))
    tiemp_results.sort(key=lambda x: x[4])
    best_tiemp_via = tiemp_results[0]
    print(">> VIA MAS RAPIDA: Via %s = %.2f min (exacto: %.4f min)" % (best_tiemp_via[0], best_tiemp_via[4], best_tiemp_via[4]))

    # Desglose por via y revestimiento
    print("\n--- DESGLOSE POR VIA Y REVESTIMIENTO ---")
    for v_code in ["A", "B", "C", "D"]:
        sub = [t for t in tramos_info if t["via"] == v_code]
        for rev in ["asfalto", "loseta", "ripio"]:
            s_rev = [t for t in sub if t["rev"] == rev]
            dm = sum(t["dist_m"] for t in s_rev)
            tm = sum(t["t_min"] for t in s_rev)
            if dm > 0:
                print("  Via %s | %-7s (%2.0f km/h): %8.2f m | %.4f min" % (v_code, rev, VELOCIDADES[rev], dm, tm))

    # Seleccionar la via mas rapida -> via_mas_rapida.shp
    via_rapida_shp = os.path.join(SALIDA_DIR, "via_mas_rapida.shp")
    arcpy.Select_analysis(vias_t_diss, via_rapida_shp, "\"via\" = '%s'" % best_tiemp_via[0])

    # =========================================================================
    # EXPORTAR GEOMETRIAS A JSON EN SCRATCH PARA FIGURAS CARTOGRAFICAS DEL WORD
    # =========================================================================
    geom_dump = {"puntos": [], "tramos": []}
    with arcpy.da.SearchCursor(puntos_shp, ["Id", "SHAPE@XY"]) as cur:
        for pid, xy in cur:
            geom_dump["puntos"].append({"id": int(pid), "x": xy[0], "y": xy[1]})
    with arcpy.da.SearchCursor(vias_tiemp, ["FID", "via", "revestimie", "DIST_M", "VEL_KMH", "TIEM_MIN", "SHAPE@"]) as cur:
        for fid, via, rev, dm, vel, tmin, geom in cur:
            coords = []
            for part in geom:
                for pt in part:
                    if pt:
                        coords.append([pt.X, pt.Y])
            geom_dump["tramos"].append({
                "fid": int(fid), "via": str(via).strip(), "rev": str(rev).strip().lower(),
                "dist_m": float(dm), "vel": float(vel), "t_min": float(tmin), "coords": coords
            })
    scratch_dir = os.path.dirname(SCRATCH_JSON)
    if not os.path.exists(scratch_dir):
        os.makedirs(scratch_dir)
    with open(SCRATCH_JSON, "w") as f:
        json.dump(geom_dump, f)

    # =========================================================================
    # ACTUALIZAR PROYECTO prac01.mxd CON RUTAS RELATIVAS
    # =========================================================================
    print("\n[C] Actualizando prac01.mxd con rutas relativas y capas de salida/ ...")
    mxd = arcpy.mapping.MapDocument(MXD_PATH)
    mxd.relativePaths = True
    df = arcpy.mapping.ListDataFrames(mxd)[0]

    remove_names = ["via_mas_corta", "via_mas_rapida", "vias_disueltas", "viasxreves_tiemp", "vias_dist", "vias_tiempo_total"]
    for rn in remove_names:
        for lyr in arcpy.mapping.ListLayers(mxd, rn, df):
            arcpy.mapping.RemoveLayer(df, lyr)
    for tname in ["tabla_distancias", "tabla_tiempos"]:
        for tv in arcpy.mapping.ListTableViews(mxd, tname, df):
            arcpy.mapping.RemoveTableView(df, tv)

    for shp_path, vis in [
        (vias_tiemp, False),
        (vias_diss, False),
        (via_corta_shp, True),
        (via_rapida_shp, True),
    ]:
        lyr = arcpy.mapping.Layer(shp_path)
        lyr.visible = vis
        arcpy.mapping.AddLayer(df, lyr, "TOP")

    # Mantener puntos encima para claridad visual
    for lyr in arcpy.mapping.ListLayers(mxd, "puntos", df):
        ref_top = arcpy.mapping.ListLayers(mxd, "", df)[0]
        if lyr.name != ref_top.name:
            arcpy.mapping.MoveLayer(df, ref_top, lyr, "BEFORE")

    arcpy.mapping.AddTableView(df, arcpy.mapping.TableView(tbl_dist))
    arcpy.mapping.AddTableView(df, arcpy.mapping.TableView(tbl_tiemp))

    mxd.save()
    del mxd
    print("    prac01.mxd actualizado correctamente (relativePaths = True).")

    # =========================================================================
    # EMPAQUETAR DIRECTORIO prac01 EN prac01.zip (EXCLUYENDO *.lock)
    # =========================================================================
    print("\n[D] Comprimiendo prac01 en %s ..." % ZIP_PATH)
    if os.path.exists(ZIP_PATH):
        os.remove(ZIP_PATH)
    zcount = 0
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(PRAC_DIR):
            for fname in files:
                if fname.lower().endswith(".lock"):
                    continue
                full = os.path.join(root, fname)
                rel = os.path.relpath(full, BASE_DIR)
                zf.write(full, rel)
                zcount += 1
    print("    ZIP generado exitosamente con %d archivos." % zcount)

if __name__ == "__main__":
    run_lab()
    print("\n=== LAB 4.6 COMPLETADO ===")
