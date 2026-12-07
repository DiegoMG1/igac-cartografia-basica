# -*- coding: utf-8 -*-
"""
IGAC Cartografía Básica 1:25.000
Complemento QGIS — Catálogo de Representación v2.3 (2023)
"""

def classFactory(iface):
    from .plugin import IGACCartografiaBasica
    return IGACCartografiaBasica(iface)
