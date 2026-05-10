import sys
import serial
import numpy as np
import pyqtgraph as pg
from PyQt5 import QtWidgets, QtCore

PORT = 'COM3'
BAUD = 115200

class SignalMonitor(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Monitor EMG")

        self.plot_widget = pg.PlotWidget()
        self.setCentralWidget(self.plot_widget)

        self.plot_widget.setBackground('k')

        self.curve = self.plot_widget.plot(pen='g')

        self.data_buffer = np.zeros(300)

        self.ser = serial.Serial(PORT, BAUD, timeout=0)

        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(1)

    def update(self):

        updated = False

        while self.ser.in_waiting:

            try:
                line = self.ser.readline().decode().strip()

                if line:

                    value = int(line)

                    self.data_buffer[:-1] = self.data_buffer[1:]
                    self.data_buffer[-1] = value

                    updated = True

            except:
                pass

        if updated:
            self.curve.setData(self.data_buffer)

if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    window = SignalMonitor()

    window.show()

    sys.exit(app.exec_())