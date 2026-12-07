# -*- coding: utf-8 -*-
import arcpy
import os

folder = r"C:\Users\ldgd2\Downloads\exa1_22018\exa1_22018"
salida_folder = os.path.join(folder, "Salida")
if not os.path.exists(salida_folder):
    os.makedirs(salida_folder)

arcpy.env.workspace = folder
arcpy.env.overwriteOutput = True

# 1. Cargar diccionarios de lookup
lote_estado = {}
with arcpy.da.SearchCursor("LoteEstado.dbf", ["Id_Lote", "estado"]) as cur:
    for lid, est in cur:
        lote_estado[int(lid)] = int(est)

estados_desc = {}
with arcpy.da.SearchCursor("Estados.dbf", ["code", "des"]) as cur:
    for c, d in cur:
        estados_desc[int(c)] = d

lote_zona = {}
with arcpy.da.SearchCursor("LoteZona.dbf", ["Id_Lote", "Id_Zona"]) as cur:
    for lid, zid in cur:
        lote_zona[int(lid)] = int(zid)

zonas_desc = {}
with arcpy.da.SearchCursor("Zonas.dbf", ["Id_zona", "zona"]) as cur:
    for zid, zname in cur:
        zonas_desc[int(zid)] = zname

# Funcion para obtener PMC segun nombre de zona
def get_pmc(zona_name):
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

# 2. Agregar campos a lotes.shp si no existen
shp_path = os.path.join(folder, "lotes.shp")
existing_fields = [f.name for f in arcpy.ListFields(shp_path)]

fields_to_add = [
    ("ESTADO_DES", "TEXT", 30),
    ("ZONA_DES", "TEXT", 30),
    ("AREA_M2", "DOUBLE", None),
    ("PMC", "DOUBLE", None),
    ("PC", "DOUBLE", None),
    ("PV", "DOUBLE", None),
    ("UTILIDAD", "DOUBLE", None)
]

for fname, ftype, flen in fields_to_add:
    if fname not in existing_fields:
        if flen:
            arcpy.AddField_management(shp_path, fname, ftype, field_length=flen)
        else:
            arcpy.AddField_management(shp_path, fname, ftype)

# 3. Calcular atributos lote por lote con UpdateCursor
total_lotes = 0
total_vendidos = 0
utilidad_total_vendidos = 0.0

utilidad_por_mz = {} # MZ -> suma utilidad vendidos

with arcpy.da.UpdateCursor(shp_path, [
    "Id_Lote", "MZ", "SHAPE@AREA", 
    "ESTADO_DES", "ZONA_DES", "AREA_M2", "PMC", "PC", "PV", "UTILIDAD"
]) as cur:
    for row in cur:
        total_lotes += 1
        lid = int(row[0]) if row[0] is not None else 0
        mz = str(row[1]).strip()
        area = float(row[2])
        
        # Estado
        est_code = lote_estado.get(lid, -1)
        est_des = estados_desc.get(est_code, "Desconocido")
        
        # Zona
        zona_id = lote_zona.get(lid, -1)
        zona_name = zonas_desc.get(zona_id, "Desconocido")
        
        pmc = get_pmc(zona_name)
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

print("Lotes procesados: %d" % total_lotes)
print("Lotes vendidos: %d" % total_vendidos)
print("Utilidad total vendidos: %.2f Bs." % utilidad_total_vendidos)

# 4. Crear Salida/utilidades.DBF
out_dbf = os.path.join(salida_folder, "utilidades.dbf")
if arcpy.Exists(out_dbf):
    arcpy.Delete_management(out_dbf)

arcpy.CreateTable_management(salida_folder, "utilidades.dbf")
arcpy.AddField_management(out_dbf, "MZ", "TEXT", field_length=20)
arcpy.AddField_management(out_dbf, "UTILIDAD", "DOUBLE")
arcpy.AddField_management(out_dbf, "CANT_VEND", "SHORT")

# Insertar datos por cada manzano
cant_por_mz = {}
with arcpy.da.SearchCursor(shp_path, ["Id_Lote", "MZ"]) as cur:
    for lid, mz in cur:
        lid_int = int(lid) if lid else 0
        if lote_estado.get(lid_int, -1) in [3, 4]:
            m = str(mz).strip()
            cant_por_mz[m] = cant_por_mz.get(m, 0) + 1

with arcpy.da.InsertCursor(out_dbf, ["MZ", "UTILIDAD", "CANT_VEND"]) as cur:
    for mz in sorted(utilidad_por_mz.keys(), key=lambda x: int(x) if x.isdigit() else x):
        u = round(utilidad_por_mz[mz], 2)
        c = cant_por_mz.get(mz, 0)
        cur.insertRow((mz, u, c))

print("Tabla generada con exito en: %s" % out_dbf)
print("Manzanos con lotes vendidos: %d" % len(utilidad_por_mz))

# 5. Configurar proyecto exa1_22018.mxd con rutas relativas
mxd_path = os.path.join(folder, "exa1_22018.mxd")
if os.path.exists(mxd_path):
    mxd = arcpy.mapping.MapDocument(mxd_path)
    mxd.relativePaths = True
    mxd.save()
    del mxd
    print("Proyecto MXD guardado con direccion relativa.")

