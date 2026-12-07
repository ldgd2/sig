# -*- coding: utf-8 -*-
"""
Network & Physical Analysis Module - Calculos de Rutas, Distancias, Velocidades y Tiempos
Util para responder preguntas tipo:
- Tiempo en minutos para recorrer una ruta a X km/h
- Distancia en km de una ruta o red vial
- Suma de tramos entre puntos P1 -> P2 -> Pn
"""

class NetworkTimeOps(object):

    @staticmethod
    def distance_km(distance_meters):
        """Convierte distancia de metros a kilometros."""
        return round(float(distance_meters) / 1000.0, 2)

    @staticmethod
    def travel_time_minutes(distance_meters, speed_kmh):
        """
        Calcula el tiempo requerido en minutos para recorrer una distancia a velocidad constante.
        Formula: t = (d_km / v_kmh) * 60 = (d_m * 60) / (v_kmh * 1000)
        """
        d_km = float(distance_meters) / 1000.0
        t_horas = d_km / float(speed_kmh)
        t_minutos = t_horas * 60.0
        return round(t_minutos, 2)

    @staticmethod
    def speed_required_kmh(distance_meters, target_time_minutes):
        """Calcula la velocidad necesaria (km/h) para recorrer una distancia en X minutos."""
        d_km = float(distance_meters) / 1000.0
        t_horas = float(target_time_minutes) / 60.0
        return round(d_km / t_horas, 2)

    @staticmethod
    def multi_segment_time(segment_meters_list, speed_kmh):
        """
        Calcula el tiempo total en minutos para una secuencia de tramos (ej: P1 -> P2 -> P3...).
        """
        total_dist_m = sum(float(d) for d in segment_meters_list)
        total_time_min = NetworkTimeOps.travel_time_minutes(total_dist_m, speed_kmh)
        return {
            "total_distance_m": round(total_dist_m, 2),
            "total_distance_km": NetworkTimeOps.distance_km(total_dist_m),
            "total_time_minutes": total_time_min,
            "segments_count": len(segment_meters_list)
        }

    @staticmethod
    def full_route_report(distance_meters, speed_kmh):
        """Genera un reporte completo fisico-espacial."""
        d_km = NetworkTimeOps.distance_km(distance_meters)
        t_min = NetworkTimeOps.travel_time_minutes(distance_meters, speed_kmh)
        t_sec = round(t_min * 60.0, 1)
        return {
            "meters": round(float(distance_meters), 2),
            "kilometers": d_km,
            "speed_kmh": float(speed_kmh),
            "time_minutes": t_min,
            "time_seconds": t_sec
        }

