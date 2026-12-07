# -*- coding: utf-8 -*-
"""
Tabular & Attribute Operations Module - Joins, Calculos, Consultas y Estadisticas
"""
import os
import arcpy

class TabularOps(object):
    def __init__(self, workspace, outputs_dir):
        self.workspace = workspace
        self.outputs_dir = outputs_dir

    def _resolve_out(self, out_name):
        if os.path.isabs(out_name):
            return out_name
        return os.path.join(self.outputs_dir, out_name)

    # -------------------------------------------------------------
    # 1. GESTION Y CALCULO DE CAMPOS Y GEOMETRIAS
    # -------------------------------------------------------------
    def add_field_if_not_exists(self, in_table, field_name, field_type, field_length=None):
        """Agrega un campo solo si no existe en la tabla."""
        fields = [f.name for f in arcpy.ListFields(in_table)]
        if field_name not in fields:
            if field_length and field_type.upper() in ["TEXT", "STRING"]:
                arcpy.AddField_management(in_table, field_name, field_type, field_length=field_length)
            else:
                arcpy.AddField_management(in_table, field_name, field_type)
            print("[TABLA] Campo '%s' (%s) agregado a %s." % (field_name, field_type, in_table))
        return field_name

    def calculate_geometry(self, in_layer, property_type, field_name, unit=None):
        """
        Calcula area, longitud o coordenadas (X, Y).
        property_type: 'AREA', 'LENGTH', 'PERIMETER_LENGTH', 'CENTROID_X', 'CENTROID_Y'
        """
        self.add_field_if_not_exists(in_layer, field_name, "DOUBLE")
        geom_props = [[field_name, property_type]]
        print("[GEOMETRIA] Calculando %s en campo '%s'..." % (property_type, field_name))
        if property_type == "AREA":
            arcpy.CalculateGeometryAttributes_management(in_layer, geom_props, area_unit=unit or "SQUARE_METERS")
        elif "LENGTH" in property_type:
            arcpy.CalculateGeometryAttributes_management(in_layer, geom_props, length_unit=unit or "METERS")
        else:
            arcpy.CalculateGeometryAttributes_management(in_layer, geom_props, coordinate_unit=unit or "METERS")
        print("[EXITO] Calculo completado en campo '%s'." % field_name)

    def calculate_area(self, in_layer, field_name="AREA_M2", unit="SQUARE_METERS"):
        """Calcula area en metros cuadrados (o HECTARES, SQUARE_KILOMETERS)."""
        self.calculate_geometry(in_layer, "AREA", field_name, unit=unit)

    def calculate_length(self, in_layer, field_name="LONG_M", unit="METERS"):
        """Calcula longitud de lineas en metros (o KILOMETERS)."""
        self.calculate_geometry(in_layer, "LENGTH", field_name, unit=unit)

    def calculate_coordinates(self, in_layer, x_field="COORD_X", y_field="COORD_Y"):
        """Calcula coordenadas X e Y de centroides o puntos."""
        self.calculate_geometry(in_layer, "CENTROID_X", x_field)
        self.calculate_geometry(in_layer, "CENTROID_Y", y_field)

    def calculate_field(self, in_table, field_name, expression, expression_type="PYTHON_9.3", code_block=None):
        """Calcula valores de un campo usando expresiones de Python o VB."""
        print("[TABLA] Calculando campo '%s' con expresion: %s" % (field_name, expression))
        arcpy.CalculateField_management(in_table, field_name, expression, expression_type=expression_type, code_block=code_block)
        print("[EXITO] Campo '%s' actualizado." % field_name)

    # -------------------------------------------------------------
    # 2. SELECCIONES Y CONSULTAS
    # -------------------------------------------------------------
    def select_by_attributes(self, in_layer, out_name, where_clause):
        """Selecciona y exporta entidades segun consulta SQL."""
        out_path = self._resolve_out(out_name)
        print("[SELECCION SQL] Consulta: %s en %s..." % (where_clause, in_layer))
        arcpy.Select_analysis(in_layer, out_path, where_clause)
        count = arcpy.GetCount_management(out_path)[0]
        print("[EXITO] Exportadas %s entidades a %s." % (count, out_path))
        return out_path

    def select_by_location(self, in_target, overlap_type, select_features, out_name=None, search_distance=None):
        """
        Selecciona espacialmente (ej: 'INTERSECT', 'COMPLETELY_CONTAINS', 'WITHIN_A_DISTANCE').
        Si out_name esta definido, exporta las entidades a una nueva capa.
        """
        temp_lyr = "temp_selection_layer"
        if arcpy.Exists(temp_lyr):
            arcpy.Delete_management(temp_lyr)
        arcpy.MakeFeatureLayer_management(in_target, temp_lyr)
        
        print("[SELECCION ESPACIAL] %s vs %s (Relacion: %s)..." % (in_target, select_features, overlap_type))
        arcpy.SelectLayerByLocation_management(temp_lyr, overlap_type, select_features, search_distance=search_distance)
        count = int(arcpy.GetCount_management(temp_lyr)[0])
        print("[EXITO] Entidades coincidentes seleccionadas: %d" % count)
        
        if out_name:
            out_path = self._resolve_out(out_name)
            arcpy.CopyFeatures_management(temp_lyr, out_path)
            print("[EXITO] Entidades exportadas a: %s" % out_path)
            arcpy.Delete_management(temp_lyr)
            return out_path
        return count

    def spatial_join(self, target_layer, join_layer, out_name, match_option="INTERSECTS", join_operation="JOIN_ONE_TO_ONE"):
        """Une atributos espaciales de una capa a otra."""
        out_path = self._resolve_out(out_name)
        print("[SPATIAL JOIN] Uniendo %s a %s (Regla: %s)..." % (join_layer, target_layer, match_option))
        arcpy.SpatialJoin_analysis(target_layer, join_layer, out_path, join_operation=join_operation, match_option=match_option)
        print("[EXITO] Spatial Join completado en: %s" % out_path)
        return out_path

    # -------------------------------------------------------------
    # 3. ESTADISTICAS Y RESUMEN TABULAR (SUMMARIZE)
    # -------------------------------------------------------------
    def summarize_statistics(self, in_table, out_table_name, case_fields, statistics_fields):
        """
        Realiza la operacion 'Summarize' clasica de ArcMap.
        case_fields: campo o lista de campos para agrupar (ej: 'MZ' o ['MZ', 'ZONA'])
        statistics_fields: lista de pares [campo, operacion], ej: [['UTILIDAD', 'SUM'], ['AREA_M2', 'MEAN']]
        """
        out_path = self._resolve_out(out_table_name)
        print("[SUMMARIZE] Agrupando por %s con estadisticas: %s..." % (case_fields, statistics_fields))
        arcpy.Statistics_analysis(in_table, out_path, statistics_fields, case_fields)
        print("[EXITO] Tabla resumen generada en: %s" % out_path)
        return out_path

