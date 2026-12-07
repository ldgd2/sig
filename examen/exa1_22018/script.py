# -*- coding: utf-8 -*-
"""
Resolucion Automatizada del Examen exa1_22018
Motor: ArcPy 10.8 (Python 2.7)
"""

import os
import sys
import arcpy

# Directorio base del examen
EXAM_DIR = r"C:\Users\ldgd2\Downloads\exa1_22018\exa1_22018"
SALIDA_DIR = os.path.join(EXAM_DIR, "Salida")

if not os.path.exists(SALIDA_DIR):
    os.makedirs(SALIDA_DIR)

arcpy.env.workspace = EXAM_DIR
arcpy.env.overwriteOutput = True

def resolver_examen():
    print("=== INICIANDO RESOLUCION: EXAMEN exa1_22018 ===")
    
    # -------------------------------------------------------------
    # 1. Cargar tablas auxiliares DBF
    # -------------------------------------------------------------
    # LoteEstado: Id_Lote -> codigo estado
    lote_estado = {}
    with arcpy.da.SearchCursor("LoteEstado.dbf", ["Id_Lote", "estado"]) as cur:
        for lid, est in cur:
            if lid is not None and est is not None:
                lote_estado[int(lid)] = int(est)
                
    # Estados: code -> descripcion
    estados_desc = {}
    with arcpy.da.SearchCursor("Estados.dbf", ["code", "des"]) as cur:
        for c, d in cur:
            if c is not None:
                estados_desc[int(c)] = d
                
    # LoteZona: Id_Lote -> Id_Zona
    lote_zona = {}
    with arcpy.da.SearchCursor("LoteZona.dbf", ["Id_Lote", "Id_Zona"]) as cur:
        for lid, zid in cur:
            if lid is not None and zid is not None:
                lote_zona[int(lid)] = int(zid)
                
    # Zonas: Id_zona -> nombre de zona
    zonas_desc = {}
    with arcpy.da.SearchCursor("Zonas.dbf", ["Id_zona", "zona"]) as cur:
        for zid, zname in cur:
            if zid is not None:
                zonas_desc[int(zid)] = zname

    def calcular_pmc(zona_name):
        if not zona_name:
            return 0.0
        z = zona_name.strip()
        if z in ["Zona A", "Zona C"]:
            return 15.25
        elif z in ["Zona B", "Zona G"]:
            return 12.75
        elif z in ["Zona D", "Zona E", "Zona F"]:
            return 13.50
        return 0.0

    # -------------------------------------------------------------
    # 2. Agregar campos requeridos a lotes.shp
    # -------------------------------------------------------------
    shp_lotes = os.path.join(EXAM_DIR, "lotes.shp")
    campos_existentes = [f.name for f in arcpy.ListFields(shp_lotes)]
    
    campos_a_agregar = [
        ("ESTADO_DES", "TEXT", 30),
        ("ZONA_DES", "TEXT", 30),
        ("AREA_M2", "DOUBLE", None),
        ("PMC", "DOUBLE", None),
        ("PC", "DOUBLE", None),
        ("PV", "DOUBLE", None),
        ("UTILIDAD", "DOUBLE", None)
    ]
    
    for fname, ftype, flen in campos_a_agregar:
        if fname not in campos_existentes:
            if flen:
                arcpy.AddField_management(shp_lotes, fname, ftype, field_length=flen)
            else:
                arcpy.AddField_management(shp_lotes, fname, ftype)

    # -------------------------------------------------------------
    # 3. Calcular atributos lote por lote
    # -------------------------------------------------------------
    total_lotes = 0
    total_vendidos = 0
    utilidad_total_vendidos = 0.0
    utilidad_por_mz = {}
    cant_por_mz = {}

    with arcpy.da.UpdateCursor(shp_lotes, [
        "Id_Lote", "MZ", "SHAPE@AREA",
        "ESTADO_DES", "ZONA_DES", "AREA_M2", "PMC", "PC", "PV", "UTILIDAD"
    ]) as cur:
        for row in cur:
            total_lotes += 1
            lid = int(row[0]) if row[0] is not None else 0
            mz = str(row[1]).strip()
            area = float(row[2])
            
            # Descripcion de Estado
            est_code = lote_estado.get(lid, -1)
            est_des = estados_desc.get(est_code, "Desconocido")
            
            # Descripcion de Zona y PMC
            zona_id = lote_zona.get(lid, -1)
            zona_name = zonas_desc.get(zona_id, "Desconocido")
            pmc = calcular_pmc(zona_name)
            
            # Calculos de precios
            pc = round(area * pmc, 2)
            pv = round(pc * 1.20, 2)
            utilidad = round(pv - pc, 2)
            
            row[3] = est_des
            row[4] = zona_name
            row[5] = round(area, 2)
            row[6] = pmc
            row[7] = pc
            row[8] = pv
            row[9] = utilidad
            cur.updateRow(row)
            
            # Lotes Vendidos: Venta Contado (3) o Venta Credito (4)
            if est_code in [3, 4]:
                total_vendidos += 1
                utilidad_total_vendidos += utilidad
                utilidad_por_mz[mz] = utilidad_por_mz.get(mz, 0.0) + utilidad
                cant_por_mz[mz] = cant_por_mz.get(mz, 0) + 1

    print("[OK] Lotes procesados: %d" % total_lotes)
    print("[OK] Lotes vendidos encontrados: %d" % total_vendidos)
    print("[OK] Utilidad total ganada: %.2f Bs." % utilidad_total_vendidos)

    # -------------------------------------------------------------
    # 4. Generar archivo Salida/utilidades.dbf
    # -------------------------------------------------------------
    out_dbf = os.path.join(SALIDA_DIR, "utilidades.dbf")
    if arcpy.Exists(out_dbf):
        arcpy.Delete_management(out_dbf)
        
    arcpy.CreateTable_management(SALIDA_DIR, "utilidades.dbf")
    arcpy.AddField_management(out_dbf, "MZ", "TEXT", field_length=20)
    arcpy.AddField_management(out_dbf, "UTILIDAD", "DOUBLE")
    arcpy.AddField_management(out_dbf, "CANT_VEND", "SHORT")

    with arcpy.da.InsertCursor(out_dbf, ["MZ", "UTILIDAD", "CANT_VEND"]) as cur:
        for mz in sorted(utilidad_por_mz.keys(), key=lambda x: int(x) if x.isdigit() else x):
            cur.insertRow((mz, round(utilidad_por_mz[mz], 2), cant_por_mz.get(mz, 0)))

    print("[OK] Archivo Salida/utilidades.dbf generado correctamente con %d manzanos." % len(utilidad_por_mz))

    # -------------------------------------------------------------
    # 5. Configurar proyecto exa1_22018.mxd con direccion relativa
    # -------------------------------------------------------------
    mxd_path = os.path.join(EXAM_DIR, "exa1_22018.mxd")
    if os.path.exists(mxd_path):
        mxd = arcpy.mapping.MapDocument(mxd_path)
        mxd.relativePaths = True
        mxd.save()
        del mxd
        print("[OK] Proyecto exa1_22018.mxd guardado con rutas relativas.")

    print("=== RESOLUCION COMPLETADA CON EXITO ===")

if __name__ == "__main__":
    resolver_examen()
