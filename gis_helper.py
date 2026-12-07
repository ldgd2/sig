# -*- coding: utf-8 -*-
"""
GIS Helper CLI - Herramienta interactiva y de linea de comandos para examenes
Permite ejecutar rapidamente desde la consola:
- Inspeccion de capas/tablas: python gis_helper.py inspect <ruta>
- Buffer rapido: python gis_helper.py buffer <capa> <distancia> <salida>
- Clip rapido: python gis_helper.py clip <capa> <mascara> <salida>
- Intersect rapido: python gis_helper.py intersect <capa1,capa2> <salida>
- Calculo de pendientes (Slope): python gis_helper.py slope <dem> <salida>
- Curvas de nivel (Contour): python gis_helper.py contour <dem> <intervalo> <salida>
- Calculo de tiempo de ruta: python gis_helper.py time <distancia_metros> <velocidad_kmh>
"""

import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from gis_engine import GisEngine

def print_help():
    print("""
=============================================================
             GIS EXAM HELPER - CLI & TOOLKIT
=============================================================
Uso:
  python gis_helper.py inspect <archivo_shp_dbf_o_mxd>
  python gis_helper.py buffer <capa_in> <distancia> <nombre_out>
  python gis_helper.py clip <capa_in> <capa_clip> <nombre_out>
  python gis_helper.py intersect <capa1,capa2> <nombre_out>
  python gis_helper.py rasterize <vector_in> <campo_val> <nombre_out>
  python gis_helper.py slope <dem_in> <nombre_out>
  python gis_helper.py contour <dem_in> <intervalo_m> <nombre_out>
  python gis_helper.py time <distancia_m> <velocidad_kmh>
=============================================================
""")

def main():
    if len(sys.argv) < 2:
        print_help()
        engine = GisEngine()
        print("[ESTADO] Engine listo en: " + sys.executable)
        return

    cmd = sys.argv[1].lower()
    engine = GisEngine()

    if cmd == "inspect":
        if len(sys.argv) < 3:
            print("Error: Debes proporcionar la ruta del archivo a inspeccionar.")
            return
        engine.inspect(sys.argv[2])

    elif cmd == "buffer":
        if len(sys.argv) < 5:
            print("Uso: buffer <capa_in> <distancia_ej: 500 METERS> <nombre_out>")
            return
        engine.buffer(sys.argv[2], sys.argv[4], sys.argv[3])

    elif cmd == "clip":
        if len(sys.argv) < 5:
            print("Uso: clip <capa_in> <capa_mascara> <nombre_out>")
            return
        engine.clip(sys.argv[2], sys.argv[3], sys.argv[4])

    elif cmd == "intersect":
        if len(sys.argv) < 4:
            print("Uso: intersect <capa1,capa2> <nombre_out>")
            return
        layers = sys.argv[2].split(",")
        engine.intersect(layers, sys.argv[3])

    elif cmd == "slope":
        if len(sys.argv) < 4:
            print("Uso: slope <dem_in> <nombre_out>")
            return
        engine.slope(sys.argv[2], sys.argv[3])

    elif cmd == "contour":
        if len(sys.argv) < 5:
            print("Uso: contour <dem_in> <intervalo> <nombre_out>")
            return
        engine.contour(sys.argv[2], sys.argv[4], float(sys.argv[3]))

    elif cmd == "time":
        if len(sys.argv) < 4:
            print("Uso: time <distancia_metros> <velocidad_kmh>")
            return
        dist = float(sys.argv[2])
        speed = float(sys.argv[3])
        rep = engine.network.full_route_report(dist, speed)
        print("\n--- REPORTE DE TIEMPO Y DISTANCIA ---")
        print("Distancia: %.2f m (%.2f km)" % (rep["meters"], rep["kilometers"]))
        print("Velocidad: %.2f km/h" % rep["speed_kmh"])
        print("Tiempo Calculado: %.2f MINUTOS (%.1f segundos)" % (rep["time_minutes"], rep["time_seconds"]))
        print("--------------------------------------\n")

    else:
        print("Comando desconocido: %s" % cmd)
        print_help()

if __name__ == "__main__":
    main()
