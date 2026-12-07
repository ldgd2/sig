# -*- coding: utf-8 -*-
"""
Raster & Surface Analysis Module - Spatial Analyst & 3D Analyst
"""
import os
import arcpy

class RasterOps(object):
    def __init__(self, workspace, outputs_dir):
        self.workspace = workspace
        self.outputs_dir = outputs_dir
        self._ensure_licenses()

    def _ensure_licenses(self):
        """Verifica y activa licencias necesarias."""
        if arcpy.CheckExtension("Spatial") == "Available":
            arcpy.CheckOutExtension("Spatial")
        if arcpy.CheckExtension("3D") == "Available":
            arcpy.CheckOutExtension("3D")

    def _resolve_out(self, out_name):
        if os.path.isabs(out_name):
            return out_name
        return os.path.join(self.outputs_dir, out_name)

    # -------------------------------------------------------------
    # 1. CONVERSION RASTER <-> VECTORIAL
    # -------------------------------------------------------------
    def feature_to_raster(self, in_features, field, out_name, cell_size=None):
        """Convierte cualquier capa vectorial a formato Raster."""
        out_path = self._resolve_out(out_name)
        print("[RASTER] Convirtiendo vector %s a raster segun campo '%s'..." % (in_features, field))
        arcpy.FeatureToRaster_conversion(in_features, field, out_path, cell_size=cell_size)
        print("[EXITO] Raster creado en: %s" % out_path)
        return out_path

    def polygon_to_raster(self, in_features, value_field, out_name, cell_size=None):
        """Convierte poligonos a raster."""
        out_path = self._resolve_out(out_name)
        print("[RASTER] Poligono a raster: %s (Campo: %s)..." % (in_features, value_field))
        arcpy.PolygonToRaster_conversion(in_features, value_field, out_path, cellsize=cell_size)
        print("[EXITO] Raster poligonal en: %s" % out_path)
        return out_path

    def raster_to_polygon(self, in_raster, out_name, simplify="SIMPLIFY"):
        """Vectoriza un raster generando poligonos."""
        out_path = self._resolve_out(out_name)
        print("[RASTER] Vectorizando raster %s a poligonos..." % in_raster)
        arcpy.RasterToPolygon_conversion(in_raster, out_path, simplify=simplify)
        print("[EXITO] Capa vectorial generada en: %s" % out_path)
        return out_path

    def raster_to_point(self, in_raster, out_name):
        """Genera un punto por cada celda de raster con su valor."""
        out_path = self._resolve_out(out_name)
        print("[RASTER] Raster a puntos: %s..." % in_raster)
        arcpy.RasterToPoint_conversion(in_raster, out_path)
        print("[EXITO] Puntos generados en: %s" % out_path)
        return out_path

    # -------------------------------------------------------------
    # 2. ANALISIS DE SUPERFICIE Y MDT / DEM (TERRENO)
    # -------------------------------------------------------------
    def slope(self, in_dem, out_name, measurement="DEGREE"):
        """
        Calcula mapa de pendientes desde un DEM.
        measurement: 'DEGREE' (grados) o 'PERCENT_RISE' (porcentaje)
        """
        out_path = self._resolve_out(out_name)
        print("[SURFACE] Calculando pendiente (Slope) en %s..." % measurement)
        from arcpy.sa import Slope
        out_slope = Slope(in_dem, output_measurement=measurement)
        out_slope.save(out_path)
        print("[EXITO] Raster de pendiente guardado en: %s" % out_path)
        return out_path

    def aspect(self, in_dem, out_name):
        """Calcula mapa de orientacion de laderas (Aspect)."""
        out_path = self._resolve_out(out_name)
        print("[SURFACE] Calculando orientacion (Aspect)...")
        from arcpy.sa import Aspect
        out_asp = Aspect(in_dem)
        out_asp.save(out_path)
        print("[EXITO] Raster de orientacion guardado en: %s" % out_path)
        return out_path

    def hillshade(self, in_dem, out_name, azimuth=315, altitude=45):
        """Genera mapa de sombreado del relieve (Hillshade)."""
        out_path = self._resolve_out(out_name)
        print("[SURFACE] Generando sombreado (Hillshade, Azimuth: %d, Altitud: %d)..." % (azimuth, altitude))
        from arcpy.sa import Hillshade
        out_hs = Hillshade(in_dem, azimuth=azimuth, altitude=altitude)
        out_hs.save(out_path)
        print("[EXITO] Raster Hillshade guardado en: %s" % out_path)
        return out_path

    def contour(self, in_dem, out_name, interval, base_contour=0):
        """
        Genera curvas de nivel vectoriales desde un DEM.
        interval: intervalo entre curvas (ej: 10, 20, 50 metros)
        """
        out_path = self._resolve_out(out_name)
        print("[SURFACE] Generando curvas de nivel (Intervalo: %s m)..." % interval)
        arcpy.Contour_3d(in_dem, out_path, interval, base_contour=base_contour)
        print("[EXITO] Curvas de nivel guardadas en: %s (Total: %s)" % (out_path, arcpy.GetCount_management(out_path)[0]))
        return out_path

    # -------------------------------------------------------------
    # 3. RECLASIFICACION Y EXTRACCION
    # -------------------------------------------------------------
    def reclassify(self, in_raster, reclass_field, remap_ranges, out_name):
        """
        Reclasifica rangos de celdas a nuevas categorias.
        remap_ranges: lista de tuplas [start, end, new_val], ej: [[0, 10, 1], [10, 25, 2], [25, 90, 3]]
        """
        out_path = self._resolve_out(out_name)
        print("[RASTER] Reclasificando raster segun %d rangos..." % len(remap_ranges))
        from arcpy.sa import Reclassify, RemapRange
        remap = RemapRange(remap_ranges)
        out_rec = Reclassify(in_raster, reclass_field, remap)
        out_rec.save(out_path)
        print("[EXITO] Raster reclasificado en: %s" % out_path)
        return out_path

    def extract_by_mask(self, in_raster, in_mask, out_name):
        """Recorta un raster usando una mascara vectorial o raster."""
        out_path = self._resolve_out(out_name)
        print("[RASTER] Extrayendo raster con mascara %s..." % in_mask)
        from arcpy.sa import ExtractByMask
        out_ext = ExtractByMask(in_raster, in_mask)
        out_ext.save(out_path)
        print("[EXITO] Raster recortado guardado en: %s" % out_path)
        return out_path

    def extract_values_to_points(self, in_points, in_raster, out_points):
        """Extrae la elevacion/valor de raster a cada punto vectorial."""
        out_path = self._resolve_out(out_points)
        print("[RASTER] Extrayendo valores de %s hacia puntos %s..." % (in_raster, in_points))
        from arcpy.sa import ExtractValuesToPoints
        ExtractValuesToPoints(in_points, in_raster, out_path)
        print("[EXITO] Puntos con valores de raster en: %s" % out_path)
        return out_path

    # -------------------------------------------------------------
    # 4. ESTADISTICAS ZONALES
    # -------------------------------------------------------------
    def zonal_statistics_as_table(self, in_zones, zone_field, in_value_raster, out_table_name, statistics_type="ALL"):
        """
        Calcula estadisticas resumen de un raster (media, max, min, suma) por cada poligono/zona.
        """
        out_path = self._resolve_out(out_table_name)
        print("[RASTER] Calculando estadisticas zonales (Zona: %s, Campo: %s)..." % (in_zones, zone_field))
        from arcpy.sa import ZonalStatisticsAsTable
        ZonalStatisticsAsTable(in_zones, zone_field, in_value_raster, out_path, "DATA", statistics_type)
        print("[EXITO] Tabla de estadisticas zonales generada en: %s" % out_path)
        return out_path

