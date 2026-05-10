import sys
import serial
import numpy as np
import pyqtgraph as pg
from PyQt5 import QtWidgets, QtCore, QtGui

# =========================
# CONFIGURACIÓN SERIAL
# =========================

PORT = 'COM3'
BAUD = 921600

# =========================
# CLASE PRINCIPAL
# =========================

class NeuroVisualizer(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Katya NeuroSync - Isaías")
        self.resize(1400, 800)

        # =========================
        # VARIABLES
        # =========================

        self.data_buffer = np.zeros(400)

        self.previous_value = 0
        self.current_state = "INICIANDO"

        # =========================
        # WIDGET CENTRAL
        # =========================

        self.central_widget = QtWidgets.QWidget()
        self.setCentralWidget(self.central_widget)

        self.main_layout = QtWidgets.QHBoxLayout(self.central_widget)

        # ============================================================
        # PANEL IZQUIERDO (GRÁFICA)
        # ============================================================

        self.plot_widget = pg.PlotWidget()

        self.plot_widget.setBackground('k')

        self.plot_widget.showGrid(x=True, y=True)

        self.plot_widget.setTitle(
            "LECTURA BIOELÉCTRICA",
            color="white",
            size="16pt"
        )

        self.plot_widget.setLabel(
            'left',
            'Actividad'
        )

        self.plot_widget.setLabel(
            'bottom',
            'Tiempo'
        )

        self.curve = self.plot_widget.plot(
            pen=pg.mkPen('lime', width=2)
        )

        self.main_layout.addWidget(self.plot_widget, 3)

        # ============================================================
        # PANEL DERECHO
        # ============================================================

        self.side_panel = QtWidgets.QFrame()

        self.side_panel.setStyleSheet("""
            background-color: #111111;
            border-left: 2px solid #00ff99;
        """)

        self.side_layout = QtWidgets.QVBoxLayout(self.side_panel)

        self.main_layout.addWidget(self.side_panel, 1)

        # ============================================================
        # TÍTULO
        # ============================================================

        self.title_label = QtWidgets.QLabel("KATYA NEUROSYNC")

        self.title_label.setStyleSheet("""
            color: #00ff99;
            font-size: 24px;
            font-weight: bold;
        """)

        self.title_label.setAlignment(QtCore.Qt.AlignCenter)

        self.side_layout.addWidget(self.title_label)

        # ============================================================
        # ESTADO MENTAL
        # ============================================================

        self.state_label = QtWidgets.QLabel("ESTADO: INICIANDO")

        self.state_label.setStyleSheet("""
            color: white;
            font-size: 18px;
            padding: 10px;
        """)

        self.side_layout.addWidget(self.state_label)

        # ============================================================
        # NEUROTRANSMISOR
        # ============================================================

        self.neuro_label = QtWidgets.QLabel(
            "NEUROTRANSMISOR: ---"
        )

        self.neuro_label.setStyleSheet("""
            color: cyan;
            font-size: 16px;
            padding: 10px;
        """)

        self.side_layout.addWidget(self.neuro_label)

        # ============================================================
        # REGIÓN CEREBRAL
        # ============================================================

        self.brain_label = QtWidgets.QLabel(
            "REGIÓN: ---"
        )

        self.brain_label.setStyleSheet("""
            color: orange;
            font-size: 16px;
            padding: 10px;
        """)

        self.side_layout.addWidget(self.brain_label)

        # ============================================================
        # DELTA
        # ============================================================

        self.delta_label = QtWidgets.QLabel(
            "DELTA: 0"
        )

        self.delta_label.setStyleSheet("""
            color: yellow;
            font-size: 16px;
            padding: 10px;
        """)

        self.side_layout.addWidget(self.delta_label)

        # ============================================================
        # ACTIVIDAD
        # ============================================================

        self.activity_label = QtWidgets.QLabel(
            "ACTIVIDAD: ESPERANDO DATOS..."
        )

        self.activity_label.setStyleSheet("""
            color: #00ff99;
            font-size: 14px;
            padding: 10px;
        """)

        self.side_layout.addWidget(self.activity_label)

        # ============================================================
        # CEREBRO SIMULADO
        # ============================================================

        self.brain_frame = QtWidgets.QFrame()

        self.brain_frame.setFixedHeight(300)

        self.brain_frame.setStyleSheet("""
            background-color: #222222;
            border: 3px solid gray;
            border-radius: 20px;
        """)

        self.brain_layout = QtWidgets.QVBoxLayout(self.brain_frame)

        









# ============================================================
        # CEREBRO VISUAL (IMAGEN)
        # ============================================================
        self.brain_layout = QtWidgets.QVBoxLayout(self.brain_frame)

        # 1. Crea el QLabel que contendrá la imagen
        self.brain_visual = QtWidgets.QLabel()
        self.brain_visual.setAlignment(QtCore.Qt.AlignCenter)

        # 2. Carga la imagen (Asegúrate de tener el archivo 'cerebro.png' en la misma carpeta)
        # Si no tienes la imagen generada, usa la que te creé anteriormente salvándola como cerebro.png
        self.pixmap = QtGui.QPixmap("cerebro.jpg")

        # 3. Escala la imagen para que quepa bien en el frame (300px de alto original)
        # Esto la ajusta manteniendo la proporción
        self.brain_visual.setPixmap(self.pixmap.scaled(
            250, 250, # Ancho, Alto máximo
            QtCore.Qt.KeepAspectRatio, 
            QtCore.Qt.SmoothTransformation
        ))

        self.brain_layout.addWidget(self.brain_visual)























        self.brain_layout.addWidget(self.brain_visual)

        self.side_layout.addWidget(self.brain_frame)

        self.side_layout.addStretch()

        # ============================================================
        # SERIAL
        # ============================================================

        try:
            self.ser = serial.Serial(PORT, BAUD, timeout=0)

            print("PUERTO SERIAL CONECTADO")

        except Exception as e:

            print("ERROR SERIAL:", e)
            sys.exit()

        # ============================================================
        # TIMER
        # ============================================================

        self.timer = QtCore.QTimer()

        self.timer.timeout.connect(self.update_signal)

        self.timer.start(1)

    # ============================================================
    # CLASIFICADOR DE SEÑALES
    # ============================================================

    def classify_signal(self, delta):

        if delta > 30000:

            return {
                "state": "ESTRÉS / IMPACTO",
                "neuro": "ADRENALINA",
                "region": "CORTEZA MOTORA",
                "color": "#ff0000",
                "activity": "ALTA ACTIVIDAD ELÉCTRICA"
            }

        elif delta > 15000:

            return {
                "state": "CONCENTRACIÓN",
                "neuro": "DOPAMINA",
                "region": "LÓBULO FRONTAL",
                "color": "#00ff99",
                "activity": "FOCO COGNITIVO"
            }

        elif delta > 7000:

            return {
                "state": "SUBVOCALIZACIÓN",
                "neuro": "GLUTAMATO",
                "region": "MANDÍBULA / TEMPORAL",
                "color": "#ffaa00",
                "activity": "MICROMOVIMIENTOS DETECTADOS"
            }

        elif delta > 3000:

            return {
                "state": "ATENCIÓN",
                "neuro": "ACETILCOLINA",
                "region": "PREFRONTAL",
                "color": "#00ccff",
                "activity": "ACTIVIDAD MODERADA"
            }

        elif delta > 1000:

            return {
                "state": "CALMA",
                "neuro": "SEROTONINA",
                "region": "ACTIVIDAD BASE",
                "color": "#00ffff",
                "activity": "SEÑAL ESTABLE"
            }

        else:

            return {
                "state": "REPOSO",
                "neuro": "GABA",
                "region": "MODO PASIVO",
                "color": "#888888",
                "activity": "BAJA ACTIVIDAD"
            }

    # ============================================================
    # ACTUALIZACIÓN GENERAL
    # ============================================================

    def update_signal(self):

        updated = False

        while self.ser.in_waiting:

            try:

                line = self.ser.readline().decode().strip()

                if line:

                    value = int(line)

                    # ====================================================
                    # BUFFER
                    # ====================================================

                    self.data_buffer[:-1] = self.data_buffer[1:]
                    self.data_buffer[-1] = value

                    # ====================================================
                    # DELTA
                    # ====================================================

                    delta = abs(value - self.previous_value)

                    self.previous_value = value

                    # ====================================================
                    # CLASIFICACIÓN
                    # ====================================================

                    result = self.classify_signal(delta)

                    # ====================================================
                    # UI
                    # ====================================================

                    self.state_label.setText(
                        f"ESTADO: {result['state']}"
                    )

                    self.neuro_label.setText(
                        f"NEUROTRANSMISOR: {result['neuro']}"
                    )

                    self.brain_label.setText(
                        f"REGIÓN: {result['region']}"
                    )

                    self.delta_label.setText(
                        f"DELTA: {delta}"
                    )

                    self.activity_label.setText(
                        f"ACTIVIDAD: {result['activity']}"
                    )

                    # ====================================================
                    # COLOR CEREBRO
                    # ====================================================

                    self.brain_visual.setStyleSheet(f"""
                        font-size: 120px;
                        color: {result['color']};
                    """)

                    self.brain_frame.setStyleSheet(f"""
                        background-color: #222222;
                        border: 3px solid {result['color']};
                        border-radius: 20px;
                    """)

                    updated = True

            except:
                pass

        # ============================================================
        # REFRESCAR GRÁFICA
        # ============================================================

        if updated:

            self.curve.setData(self.data_buffer)

# ================================================================
# MAIN
# ================================================================

if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    window = NeuroVisualizer()

    window.show()

    sys.exit(app.exec_())