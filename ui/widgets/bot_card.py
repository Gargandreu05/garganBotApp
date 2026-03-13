from PyQt6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import pyqtSignal

class BotCard(QFrame):
    \"\"\"
    Custom widget representating a bot control unit.
    \"\"\"
    start_clicked = pyqtSignal(str)
    stop_clicked = pyqtSignal(str)
    view_logs_clicked = pyqtSignal(str)

    def __init__(self, name: str, description: str):
        super().__init__()
        self.setObjectName("BotCard")
        self.bot_name = name
        
        layout = QVBoxLayout(self)
        
        # Header: Name and Status
        header_layout = QHBoxLayout()
        self.name_label = QLabel(name)
        self.name_label.setObjectName("HeaderLabel")
        
        self.status_label = QLabel("● INACTIVE")
        self.status_label.setObjectName("StatusInactive")
        
        header_layout.addWidget(self.name_label)
        header_layout.addStretch()
        header_layout.addWidget(self.status_label)
        layout.addLayout(header_layout)
        
        # Description
        desc_label = QLabel(description)
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("color: #888888; font-size: 11px;")
        layout.addWidget(desc_label)
        
        layout.addSpacing(10)
        
        # Controls
        btn_layout = QHBoxLayout()
        self.start_btn = QPushButton("START")
        self.start_btn.setObjectName("StartButton")
        self.start_btn.clicked.connect(lambda: self.start_clicked.emit(self.bot_name))
        
        self.stop_btn = QPushButton("STOP")
        self.stop_btn.setObjectName("StopButton")
        self.stop_btn.clicked.connect(lambda: self.stop_clicked.emit(self.bot_name))
        
        self.logs_btn = QPushButton("CONSOLE")
        self.logs_btn.clicked.connect(lambda: self.view_logs_clicked.emit(self.bot_name))
        
        btn_layout.addWidget(self.start_btn)
        btn_layout.addWidget(self.stop_btn)
        btn_layout.addWidget(self.logs_btn)
        layout.addLayout(btn_layout)

    def set_status(self, status: str):
        self.status_label.setText(f"● {status.upper()}")
        if status.lower() == "active":
            self.status_label.setObjectName("StatusActive")
        elif status.lower() == "error":
            self.status_label.setObjectName("StatusError")
        else:
            self.status_label.setObjectName("StatusInactive")
        
        # Forces style refresh
        self.status_label.setStyle(self.status_label.style())
