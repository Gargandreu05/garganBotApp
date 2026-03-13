"""
Cyberpunk UI Theme for GarganTech Command Center.
"""

CYBERPUNK_QSS = """
/* Global Styles */
QMainWindow {
    background-color: #050505;
}

QWidget {
    color: #e0e0e0;
    font-family: 'Segoe UI', 'Ubuntu', sans-serif;
}

/* Backgrounds */
#CentralWidget {
    background-color: #050505;
}

/* Sidebar / Dashboard */
#HardwareSidebar {
    background-color: #0d0d0d;
    border-right: 1px solid #7d2ae8;
}

/* Cards */
QFrame#BotCard {
    background-color: #0d0d0d;
    border: 1px solid #333333;
    border-radius: 8px;
}

QFrame#BotCard:hover {
    border: 1px solid #7d2ae8;
}

/* Labels */
QLabel#TitleLabel {
    color: #b388ff;
    font-weight: bold;
    font-size: 18px;
    text-transform: uppercase;
    letter-spacing: 2px;
}

QLabel#HeaderLabel {
    color: #7d2ae8;
    font-weight: bold;
    font-size: 14px;
    text-transform: uppercase;
}

QLabel#ValueLabel {
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 16px;
    color: #b388ff;
}

/* Buttons */
QPushButton {
    background-color: #0d0d0d;
    border: 1px solid #7d2ae8;
    color: #b388ff;
    padding: 8px 16px;
    border-radius: 4px;
    font-weight: bold;
    text-transform: uppercase;
}

QPushButton:hover {
    background-color: #7d2ae8;
    color: #050505;
}

QPushButton:pressed {
    background-color: #b388ff;
    border-color: #b388ff;
}

QPushButton#StartButton {
    border-color: #7d2ae8;
}

QPushButton#StopButton {
    border-color: #ff5555;
    color: #ff5555;
}

QPushButton#StopButton:hover {
    background-color: #ff5555;
    color: #050505;
}

/* Terminal */
QPlainTextEdit#LogTerminal {
    background-color: #000000;
    border: 1px solid #333333;
    color: #00ff41; /* Classic Matrix Green or use Purple? User said Monospace for logs */
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 12px;
}

/* ProgressBar */
QProgressBar {
    border: 1px solid #333333;
    border-radius: 2px;
    background-color: #0d0d0d;
    text-align: center;
    height: 10px;
}

QProgressBar::chunk {
    background-color: qlineargradient(spread:pad, x1:0, y1:0.5, x2:1, y2:0.5, stop:0 #7d2ae8, stop:1 #b388ff);
}

/* Status Indicators */
QLabel#StatusActive { color: #b388ff; }
QLabel#StatusInactive { color: #555555; }
QLabel#StatusError { color: #ff5555; }

/* ScrollBars */
QScrollBar:vertical {
    border: none;
    background: #050505;
    width: 8px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background: #333333;
    min-height: 20px;
    border-radius: 4px;
}

QScrollBar::handle:vertical:hover {
    background: #7d2ae8;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
"""
