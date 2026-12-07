# -*- coding: utf-8 -*-
"""
GIS Suite Engine - Fachada Unificada de Geoprocesamiento Profesional
Integra:
  - VectorOps (Proximidad, Superposicion, Limites)
  - RasterOps (Spatial Analyst, 3D Analyst, Superficies, DEM)
  - TabularOps (Joins, SQL, Geometrias, Summarize)
  - CartoOps (Proyectos MXD, Mapas, Exportacion PNG/PDF)
  - NetworkTimeOps (Fisica de Rutas, Tiempos y Velocidades)
"""

import os
import sys
import arcpy

# Agregar la carpeta modules al sys.path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODULES_DIR = os.path.join(BASE_DIR, "modules")
if MODULES_DIR not in sys.path:
    sys.path.insert(0, MODULES_DIR)

from vector_ops import VectorOps
from raster_ops import RasterOps
from tabular_ops import TabularOps
from carto_ops import CartoOps
from network_time import NetworkTimeOps

# Configuracion global de ArcGIS
arcpy.env.overwriteOutput = True

class GisEngine(object):

    def __init__(self, workspace=None):
        self.workspace = workspace or BASE_DIR
        self.inputs_dir = os.path.join(self.workspace, "inputs")
        self.outputs_dir = os.path.join(self.workspace, "outputs")
        
        # Crear directorios si no existen
        for d in [self.inputs_dir, self.outputs_dir]:
            if not os.path.exists(d):
                os.makedirs(d)

        arcpy.env.workspace = self.workspace

        # Instanciar sub-modulos
        self.vector = VectorOps(self.workspace, self.outputs_dir)
        self.raster = RasterOps(self.workspace, self.outputs_dir)
        self.tabular = TabularOps(self.workspace, self.outputs_dir)
        self.carto = CartoOps(self.workspace, self.outputs_dir)
        self.network = NetworkTimeOps()

    # =============================================================
    # INSPECCION UNIVERSAL DE DATOS
    # =============================================================
    def inspect(self, dataset_path):
        """Inspecciona Shapefiles, Tablas DBF, Rasters o MXDs."""
        print("\n==============================================")
        print(" [INSPECCION DE DATOS]: %s" % dataset_path)
        print("==============================================")

        if not arcpy.Exists(dataset_path) and not os.path.exists(dataset_path):
            print("[ERROR] El archivo no existe: %s" % dataset_path)
            return None

        # Si es un proyecto ArcMap .mxd
        if dataset_path.lower().endswith(".mxd"):
            return self.carto.list_layers(dataset_path)

        desc = arcpy.Describe(dataset_path)
        info = {
            "name": desc.name,
            "dataType": desc.dataType,
            "catalogPath": desc.catalogPath
        }

        if hasattr(desc, "shapeType"):
            info["shapeType"] = desc.shapeType
        if hasattr(desc, "spatialReference") and desc.spatialReference:
            info["spatialReference"] = desc.spatialReference.name

        try:
            count = int(arcpy.GetCount_management(dataset_path)[0])
            info["count"] = count
        except Exception:
            info["count"] = "N/A"

        # Campos
        try:
            fields = [(f.name, f.type) for f in arcpy.ListFields(dataset_path)]
            info["fields"] = fields
        except Exception:
            info["fields"] = []

        # Info de raster si aplica
        if desc.dataType in ["RasterDataset", "RasterLayer"]:
            if hasattr(desc, "bandCount"):
                info["bands"] = desc.bandCount
            if hasattr(desc, "meanCellWidth"):
                info["cellSize"] = (desc.meanCellWidth, desc.meanCellHeight)

        print("Nombre: %s" % info["name"])
        print("Tipo de Dato: %s" % info["dataType"])
        if "shapeType" in info:
            print("Geometria: %s" % info["shapeType"])
        if "spatialReference" in info:
            print("CRS: %s" % info["spatialReference"])
        print("Cantidad de Entidades/Filas: %s" % str(info["count"]))
        if "cellSize" in info:
            print("Tamano de Celda: %s" % str(info["cellSize"]))
        if info["fields"]:
            print("Campos (%d):" % len(info["fields"]))
            for fn, ft in info["fields"][:15]:
                print("  - %s (%s)" % (fn, ft))
            if len(info["fields"]) > 15:
                print("  ... y %d campos mas." % (len(info["fields"]) - 15))

        print("==============================================\n")
        return info

    # =============================================================
    # ATAJOS DIRECTOS MAS FRECUENTES EN EXAMENES
    # =============================================================
    # Vectoriales
    def buffer(self, in_layer, out_name, distance, dissolve_option="NONE"):
        return self.vector.buffer(in_layer, out_name, distance, dissolve_option)

    def clip(self, in_layer, clip_layer, out_name):
        return self.vector.clip(in_layer, clip_layer, out_name)

    def intersect(self, layers_list, out_name):
        return self.vector.intersect(layers_list, out_name)

    def union(self, layers_list, out_name):
        return self.vector.union(layers_list, out_name)

    def dissolve(self, in_layer, out_name, dissolve_fields=None, statistics_fields=None):
        return self.vector.dissolve(in_layer, out_name, dissolve_fields, statistics_fields)

    # Raster & Superficie
    def feature_to_raster(self, in_features, field, out_name, cell_size=None):
        return self.raster.feature_to_raster(in_features, field, out_name, cell_size)

    def raster_to_polygon(self, in_raster, out_name):
        return self.raster.raster_to_polygon(in_raster, out_name)

    def slope(self, in_dem, out_name, measurement="DEGREE"):
        return self.raster.slope(in_dem, out_name, measurement)

    def hillshade(self, in_dem, out_name):
        return self.raster.hillshade(in_dem, out_name)

    def contour(self, in_dem, out_name, interval):
        return self.raster.contour(in_dem, out_name, interval)

    # Tabulares & Calculos
    def calculate_area(self, in_layer, field_name="AREA_M2", unit="SQUARE_METERS"):
        return self.tabular.calculate_area(in_layer, field_name, unit)

    def calculate_length(self, in_layer, field_name="LONG_M", unit="METERS"):
        return self.tabular.calculate_length(in_layer, field_name, unit)

    def select_by_attributes(self, in_layer, out_name, where_clause):
        return self.tabular.select_by_attributes(in_layer, out_name, where_clause)

    def spatial_join(self, target_layer, join_layer, out_name):
        return self.tabular.spatial_join(target_layer, join_layer, out_name)

    def summarize(self, in_table, out_table_name, case_fields, statistics_fields):
        return self.tabular.summarize_statistics(in_table, out_table_name, case_fields, statistics_fields)

    # Mapas y Rutas
    def export_map(self, mxd_path, out_image_name="mapa_final.png", resolution=300):
        return self.carto.export_to_png(mxd_path, out_image_name, resolution)

    def route_time(self, distance_meters, speed_kmh):
        return self.network.travel_time_minutes(distance_meters, speed_kmh)

if __name__ == "__main__":
    engine = GisEngine()
    print("GIS Engine Unificado cargado exitosamente.")
    print("Modulos disponibles: vector, raster, tabular, carto, network.")
