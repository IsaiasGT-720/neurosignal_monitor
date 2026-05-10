import sys
import serial
import numpy as np
import pyqtgraph as pg
from PyQt5 import QtWidgets, QtCore, QtGui
import random
import math

# =========================
# CONFIGURACIÓN SERIAL
# =========================
PORT = 'COM3'
BAUD = 921600

class NeuroVisualizer(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Katya NeuroSync - Isaías")
        self.resize(1400, 800)

        # Variables de control
        self.data_buffer = np.zeros(400)
        self.previous_value = 0
        self.sim_time = 0
        self.use_simulation = False

        # Widget Central
        self.central_widget = QtWidgets.QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QtWidgets.QHBoxLayout(self.central_widget)

        # PANEL IZQUIERDO (GRÁFICA)
        self.plot_widget = pg.PlotWidget()
        self.plot_widget.setBackground('k')
        self.plot_widget.showGrid(x=True, y=True)
        self.plot_widget.setTitle("LECTURA BIOELÉCTRICA", color="white", size="16pt")
        self.curve = self.plot_widget.plot(pen=pg.mkPen('#00ff99', width=2))
        self.main_layout.addWidget(self.plot_widget, 3)

        # PANEL DERECHO (UI)
        self.side_panel = QtWidgets.QFrame()
        self.side_panel.setStyleSheet("background-color: #111111; border-left: 2px solid #00ff99;")
        self.side_layout = QtWidgets.QVBoxLayout(self.side_panel)
        self.main_layout.addWidget(self.side_panel, 1)

        # Labels de información
        self.title_label = QtWidgets.QLabel("KATYA NEUROSYNC")
        self.title_label.setStyleSheet("color: #00ff99; font-size: 24px; font-weight: bold;")
        self.side_layout.addWidget(self.title_label)

        self.state_label = QtWidgets.QLabel("ESTADO: INICIANDO")
        self.state_label.setStyleSheet("color: white; font-size: 18px; padding: 5px;")
        self.side_layout.addWidget(self.state_label)

        self.neuro_label = QtWidgets.QLabel("NEUROTRANSMISOR: ---")
        self.neuro_label.setStyleSheet("color: cyan; font-size: 16px; padding: 5px;")
        self.side_layout.addWidget(self.neuro_label)

        self.brain_label = QtWidgets.QLabel("REGIÓN: ---")
        self.brain_label.setStyleSheet("color: orange; font-size: 16px; padding: 5px;")
        self.side_layout.addWidget(self.brain_label)

        self.delta_label = QtWidgets.QLabel("DELTA: 0")
        self.delta_label.setStyleSheet("color: yellow; font-size: 16px; padding: 5px;")
        self.side_layout.addWidget(self.delta_label)

        self.activity_label = QtWidgets.QLabel("ACTIVIDAD: ESPERANDO...")
        self.activity_label.setStyleSheet("color: #00ff99; font-size: 14px; padding: 5px;")
        self.side_layout.addWidget(self.activity_label)

        # CEREBRO VISUAL (IMAGEN)
        self.brain_frame = QtWidgets.QFrame()
        self.brain_frame.setFixedHeight(300)
        self.brain_frame.setStyleSheet("background-color: #222222; border: 3px solid gray; border-radius: 20px;")
        self.brain_inner_layout = QtWidgets.QVBoxLayout(self.brain_frame)
        
        self.brain_visual = QtWidgets.QLabel()
        self.brain_visual.setAlignment(QtCore.Qt.AlignCenter)
        
        self.pixmap = QtGui.QPixmap("cerebro.jpg")
        if not self.pixmap.isNull():
            self.brain_visual.setPixmap(self.pixmap.scaled(250, 250, QtCore.Qt.KeepAspectRatio, QtCore.Qt.SmoothTransformation))
        else:
            self.brain_visual.setText("🧠")
            self.brain_visual.setStyleSheet("font-size: 100px;")

        self.brain_inner_layout.addWidget(self.brain_visual)
        self.side_layout.addWidget(self.brain_frame)
        self.side_layout.addStretch()

        # CONEXIÓN SERIAL
        try:
            self.ser = serial.Serial(PORT, BAUD, timeout=0)
            print("PUERTO SERIAL CONECTADO")
        except Exception as e:
            print(f"ERROR SERIAL: {e}. Activando modo simulación.")
            self.use_simulation = True

        # TIMER DE ACTUALIZACIÓN
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_signal)
        self.timer.start(10) # 100Hz

    def classify_signal(self, delta):
        if delta > 30000: return {"state": "ESTRÉS / IMPACTO", "neuro": "ADRENALINA", "region": "CORTEZA MOTORA", "color": "#ff0000", "activity": "ALTA ACTIVIDAD"}
        elif delta > 15000: return {"state": "CONCENTRACIÓN", "neuro": "DOPAMINA", "region": "LÓBULO FRONTAL", "color": "#00ff99", "activity": "FOCO COGNITIVO"}
        elif delta > 7000: return {"state": "SUBVOCALIZACIÓN", "neuro": "GLUTAMATO", "region": "MANDÍBULA", "color": "#ffaa00", "activity": "MICROMOVIMIENTOS"}
        elif delta > 3000: return {"state": "ATENCIÓN", "neuro": "ACETILCOLINA", "region": "PREFRONTAL", "color": "#00ccff", "activity": "ACTIVIDAD MODERADA"}
        elif delta > 1000: return {"state": "CALMA", "neuro": "SEROTONINA", "region": "BASE", "color": "#00ffff", "activity": "SEÑAL ESTABLE"}
        else: return {"state": "REPOSO", "neuro": "GABA", "region": "PASIVO", "color": "#888888", "activity": "BAJA ACTIVIDAD"}

    def update_signal(self):
        values = []
        if self.use_simulation:
            self.sim_time += 0.05
            val = abs(20000 * math.sin(self.sim_time) + random.uniform(-2000, 2000))
            if random.random() > 0.98: val += 40000 # Simular pico
            values.append(int(val))
        else:
            try:
                while self.ser.in_waiting:
                    line = self.ser.readline().decode().strip()
                    if line: values.append(int(line))
            except:
                self.use_simulation = True

        for value in values:
            self.data_buffer[:-1] = self.data_buffer[1:]
            self.data_buffer[-1] = value
            delta = abs(value - self.previous_value)
            self.previous_value = value
            
            res = self.classify_signal(delta)
            
            # Actualización UI
            self.state_label.setText(f"ESTADO: {res['state']}")
            self.neuro_label.setText(f"NEURO: {res['neuro']}")
            self.brain_label.setText(f"REGIÓN: {res['region']}")
            self.delta_label.setText(f"DELTA: {int(delta)}")
            self.activity_label.setText(f"ACT: {res['activity']}")
            self.brain_frame.setStyleSheet(f"background-color: #222222; border: 3px solid {res['color']}; border-radius: 20px;")
            
        self.curve.setData(self.data_buffer)

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = NeuroVisualizer()
    window.show()
    sys.exit(app.exec_())