# -*- coding: utf-8 -*-
"""
Clase principal del complemento QGIS.
"""
import os
from PyQt5.QtWidgets import QAction
from PyQt5.QtGui import QIcon


class IGACCartografiaBasica:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.dlg = None

    def initGui(self):
        icon_path = os.path.join(os.path.dirname(__file__), "icon.png")
        icon = QIcon(icon_path) if os.path.exists(icon_path) else QIcon()
        self.action = QAction(icon,
                              "Cartografía Básica IGAC 1:25.000",
                              self.iface.mainWindow())
        self.action.triggered.connect(self.run)
        self.iface.addToolBarIcon(self.action)
        self.iface.addPluginToMenu("IGAC Cartografía Básica", self.action)

    def unload(self):
        self.iface.removePluginMenu("IGAC Cartografía Básica", self.action)
        self.iface.removeToolBarIcon(self.action)
        if self.dlg:
            self.dlg.close()
            self.dlg = None

    def run(self):
        from .configurar_municipio_igac_gui import VentanaIGAC
        if self.dlg is None or not self.dlg.isVisible():
            self.dlg = VentanaIGAC(self.iface.mainWindow())
        self.dlg.show()
        self.dlg.raise_()
        self.dlg.activateWindow()
