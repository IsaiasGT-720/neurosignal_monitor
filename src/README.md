NeuroSignal Monitor

Experimental system for acquiring and visualizing bioelectrical signals using an ESP32-C3 and an ADS1232.
The project originated as independent research focused on capturing small electrical variations produced by muscle activity and internal body movements. 
The system allows for real-time signal visualization through an interface developed in Python.
Currently, the prototype primarily works with low-amplitude EMG signals obtained from:
- jaw,
- face,
- neck,
- fingers,
- forearm.


Hardware Used

- ESP32-C3 Super Mini
- CJMCU-1232 (ADS1232)
- Copper electrodes
- USB cable
- PC with Python


Connections

| ADS1232 | ESP32-C3 |



| DOUT    | GPIO 9   |

| SCLK    | GPIO 8   |

| PDWN    | GPIO 4   |

| VCC     | 3.3V     |

| GND     | GND      |



Operation

The ADS1232 amplifies small electrical variations from the human body and converts them into digital data.
The ESP32-C3 receives these samples and transmits them via serial port to Python, where they are processed and visualized in real time using PyQtGraph.

The application allows observation of:
- sudden changes,
- muscle activity,
- electrical noise,
- micro-variations in the body,
- saturations,
- fluctuations caused by movement or tension.


Software used.

Firmware
- Arduino IDE
- ESP32 Board Package

Interface
-Python 3
-PyQt5
-PyQtGraph
-NumPy
-PySerial


Installation

pip install pyqt5 pyqtgraph numpy pyserial