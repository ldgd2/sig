# -*- coding: utf-8 -*-
"""
Cartography & Map Document Module - Automatizacion de Proyectos ArcMap (.mxd)
"""
import os
import arcpy

class CartoOps(object):
    def __init__(self, workspace, outputs_dir):
        self.workspace = workspace
        self.outputs_dir = outputs_dir

    def _resolve_out(self, out_name):
        if os.path.isabs(out_name):
            return out_name
        return os.path.join(self.outputs_dir, out_name)

    def list_layers(self, mxd_path):
        """Lista todas las capas activas en un proyecto .mxd."""
        print("[CARTO] Inspeccionando capas de %s..." % mxd_path)
        mxd = arcpy.mapping.MapDocument(mxd_path)
        layers = [lyr.name for lyr in arcpy.mapping.ListLayers(mxd)]
        del mxd
        print("[EXITO] Capas encontradas (%d): %s" % (len(layers), ", ".join(layers)))
        return layers

    def add_layer(self, mxd_path, layer_path, position="TOP"):
        """Agrega una capa (.shp o .lyr) al proyecto .mxd y guarda."""
        print("[CARTO] Agregando capa %s a %s..." % (layer_path, mxd_path))
        mxd = arcpy.mapping.MapDocument(mxd_path)
        df = arcpy.mapping.ListDataFrames(mxd)[0]
        new_layer = arcpy.mapping.Layer(layer_path)
        arcpy.mapping.AddLayer(df, new_layer, position)
        mxd.save()
        del mxd
        print("[EXITO] Capa agregada correctamente.")

    def set_relative_paths(self, mxd_path, state=True):
        """Activa o desactiva las rutas relativas en el proyecto .mxd."""
        mxd = arcpy.mapping.MapDocument(mxd_path)
        mxd.relativePaths = state
        mxd.save()
        del mxd
        print("[CARTO] Rutas relativas configuradas en: %s (Estado: %s)" % (mxd_path, state))

    def export_to_png(self, mxd_path, out_image_name="mapa_final.png", resolution=300):
        """Renderiza y exporta el mapa visualmente a imagen PNG de alta definicion."""
        out_img = self._resolve_out(out_image_name)
        print("[CARTO] Exportando mapa a PNG (%d DPI): %s..." % (resolution, out_img))
        mxd = arcpy.mapping.MapDocument(mxd_path)
        arcpy.mapping.ExportToPNG(mxd, out_img, resolution=resolution)
        del mxd
        print("[EXITO] Imagen de mapa generada en: %s" % out_img)
        return out_img

    def export_to_pdf(self, mxd_path, out_pdf_name="mapa_final.pdf", resolution=300):
        """Exporta el mapa a formato PDF vectorial de impresion."""
        out_pdf = self._resolve_out(out_pdf_name)
        print("[CARTO] Exportando mapa a PDF: %s..." % out_pdf)
        mxd = arcpy.mapping.MapDocument(mxd_path)
        arcpy.mapping.ExportToPDF(mxd, out_pdf, resolution=resolution)
        del mxd
        print("[EXITO] PDF generado en: %s" % out_pdf)
        return out_pdf

