# -*- coding: utf-8 -*-
"""
Vector Operations Module - Proximidad y Superposicion (Overlay)
"""
import os
import arcpy

class VectorOps(object):
    def __init__(self, workspace, outputs_dir):
        self.workspace = workspace
        self.outputs_dir = outputs_dir

    def _resolve_out(self, out_name):
        if os.path.isabs(out_name):
            return out_name
        return os.path.join(self.outputs_dir, out_name)

    def buffer(self, in_layer, out_name, distance, dissolve_option="NONE", line_side="FULL", line_end_type="ROUND"):
        """
        Genera area de influencia (Buffer).
        distance: ej: '500 METERS', '2 KILOMETERS', '100 FEET'
        dissolve_option: 'NONE', 'ALL', 'LIST'
        """
        out_path = self._resolve_out(out_name)
        print("[VECTOR] Ejecutando Buffer sobre %s (Distancia: %s)..." % (in_layer, distance))
        arcpy.Buffer_analysis(in_layer, out_path, distance, line_side=line_side, line_end_type=line_end_type, dissolve_option=dissolve_option)
        count = arcpy.GetCount_management(out_path)[0]
        print("[EXITO] Buffer generado en: %s (Entidades: %s)" % (out_path, count))
        return out_path

    def multiple_ring_buffer(self, in_layer, out_name, distances, unit="Meters", dissolve_option="ALL"):
        """
        Buffer con multiples anillos concentricos.
        distances: lista de distancias numericas, ej: [100, 300, 500]
        """
        out_path = self._resolve_out(out_name)
        print("[VECTOR] Ejecutando Multiple Ring Buffer: %s %s..." % (distances, unit))
        arcpy.MultipleRingBuffer_analysis(in_layer, out_path, distances, unit, dissolve_option=dissolve_option)
        print("[EXITO] Multi-Buffer generado en: %s" % out_path)
        return out_path

    def near(self, in_features, near_features, search_radius=None, location=False, angle=False):
        """
        Calcula la distancia al elemento mas cercano y agrega NEAR_FID y NEAR_DIST.
        """
        print("[VECTOR] Calculando cercania (Near) de %s a %s..." % (in_features, near_features))
        arcpy.Near_analysis(in_features, near_features, search_radius=search_radius, location=location, angle=angle)
        print("[EXITO] Campos NEAR_FID y NEAR_DIST actualizados en %s." % in_features)
        return in_features

    def clip(self, in_layer, clip_layer, out_name):
        """Recorta una capa vectorial usando otra como mascara."""
        out_path = self._resolve_out(out_name)
        print("[VECTOR] Recortando (Clip) %s con %s..." % (in_layer, clip_layer))
        arcpy.Clip_analysis(in_layer, clip_layer, out_path)
        print("[EXITO] Clip generado en: %s" % out_path)
        return out_path

    def intersect(self, layers_list, out_name, join_attributes="ALL", output_type="INPUT"):
        """Interseccion geometrica entre 2 o mas capas."""
        out_path = self._resolve_out(out_name)
        print("[VECTOR] Intersectando capas: %s..." % layers_list)
        arcpy.Intersect_analysis(layers_list, out_path, join_attributes=join_attributes, output_type=output_type)
        print("[EXITO] Intersect generado en: %s (Total: %s)" % (out_path, arcpy.GetCount_management(out_path)[0]))
        return out_path

    def union(self, layers_list, out_name, joins_attributes="ALL"):
        """Union geometrica completa de poligonos."""
        out_path = self._resolve_out(out_name)
        print("[VECTOR] Uniendo capas (Union): %s..." % layers_list)
        arcpy.Union_analysis(layers_list, out_path, joins_attributes=joins_attributes)
        print("[EXITO] Union generada en: %s" % out_path)
        return out_path

    def erase(self, in_layer, erase_layer, out_name):
        """Borra las partes de la capa de entrada que caen dentro de la capa erase."""
        out_path = self._resolve_out(out_name)
        print("[VECTOR] Borrando (Erase) en %s segun %s..." % (in_layer, erase_layer))
        arcpy.Erase_analysis(in_layer, erase_layer, out_path)
        print("[EXITO] Erase generado en: %s" % out_path)
        return out_path

    def dissolve(self, in_layer, out_name, dissolve_fields=None, statistics_fields=None):
        """
        Disuelve limites entre entidades adyacentes segun campo comun.
        statistics_fields: lista de pares, ej: [["AREA_M2", "SUM"], ["POBLACION", "MEAN"]]
        """
        out_path = self._resolve_out(out_name)
        print("[VECTOR] Disolviendo limites (Dissolve) segun campos: %s..." % dissolve_fields)
        arcpy.Dissolve_management(in_layer, out_path, dissolve_field=dissolve_fields, statistics_fields=statistics_fields)
        print("[EXITO] Dissolve generado en: %s" % out_path)
        return out_path

    def symmetrical_difference(self, in_layer, update_layer, out_name):
        """Diferencia simetrica (guarda las partes que no se superponen)."""
        out_path = self._resolve_out(out_name)
        print("[VECTOR] Diferencia simetrica entre %s y %s..." % (in_layer, update_layer))
        arcpy.SymDiff_analysis(in_layer, update_layer, out_path)
        print("[EXITO] SymDiff generado en: %s" % out_path)
        return out_path

