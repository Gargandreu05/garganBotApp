from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QProgressBar, QFrame, QPlainTextEdit, QScrollArea
)
from PyQt6.QtCore import Qt, pyqtSlot
from ui.widgets.bot_card import BotCard

class Dashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GarganTech // Command Center")
        self.resize(1200, 800)
        
        # Central Content
        central_widget = QWidget()
        central_widget.setObjectName("CentralWidget")
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 1. Hardware Sidebar (Left)
        sidebar = QFrame()
        sidebar.setObjectName("HardwareSidebar")
        sidebar.setFixedWidth(280)
        sidebar_layout = QVBoxLayout(sidebar)
        
        sidebar_layout.addWidget(QLabel("SYSTEM_MONITOR"))
        
        # CPU Monitor
        sidebar_layout.addSpacing(20)
        sidebar_layout.addWidget(QLabel("CPU USAGE"))
        self.cpu_bar = QProgressBar()
        self.cpu_label = QLabel("0.0%")
        self.cpu_label.setObjectName("ValueLabel")
        sidebar_layout.addWidget(self.cpu_bar)
        sidebar_layout.addWidget(self.cpu_label)

        # RAM Monitor
        sidebar_layout.addSpacing(20)
        sidebar_layout.addWidget(QLabel("MEMORY LOAD"))
        self.ram_bar = QProgressBar()
        self.ram_label = QLabel("0.0 / 0.0 GB")
        self.ram_label.setObjectName("ValueLabel")
        sidebar_layout.addWidget(self.ram_bar)
        sidebar_layout.addWidget(self.ram_label)

        # Temperature
        sidebar_layout.addSpacing(20)
        sidebar_layout.addWidget(QLabel("THERMAL STATE"))
        self.temp_label = QLabel("0.0°C")
        self.temp_label.setObjectName("ValueLabel")
        sidebar_layout.addWidget(self.temp_label)

        sidebar_layout.addStretch()
        main_layout.addWidget(sidebar)

        # 2. Main Content Area (Center + Right)
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(20, 20, 20, 20)
        content_layout.setSpacing(20)

        # Top Bar: Title
        self.title_label = QLabel("GARGANTECH // CORE_SYSTEM")
        self.title_label.setObjectName("TitleLabel")
        content_layout.addWidget(self.title_label)

        # Bot Cards Area
        cards_scroll = QScrollArea()
        cards_scroll.setWidgetResizable(True)
        cards_scroll.setStyleSheet("background: transparent; border: none;")
        
        cards_container = QWidget()
        cards_container.setStyleSheet("background: transparent;")
        self.cards_grid = QHBoxLayout(cards_container)
        self.cards_grid.setSpacing(20)
        
        # We will add cards dynamically or in main
        self.bot_cards: dict[str, BotCard] = {}
        
        cards_scroll.setWidget(cards_container)
        content_layout.addWidget(cards_scroll, stretch=1)

        # 3. Live Log Terminal (Bottom)
        terminal_container = QVBoxLayout()
        self.terminal_label = QLabel("ACTIVE_LOG_STREAM: [NONE]")
        self.terminal_label.setObjectName("HeaderLabel")
        terminal_container.addWidget(self.terminal_label)
        
        self.log_terminal = QPlainTextEdit()
        self.log_terminal.setObjectName("LogTerminal")
        self.log_terminal.setReadOnly(True)
        self.log_terminal.setMaximumBlockCount(1000)  # Prevents memory bloat from long logs
        terminal_container.addWidget(self.log_terminal, stretch=2)
        
        content_layout.addLayout(terminal_container)
        
        main_layout.addLayout(content_layout, stretch=1)

    @pyqtSlot(dict)
    def update_stats(self, stats: dict):
        self.cpu_bar.setValue(int(stats["cpu_percent"]))
        self.cpu_label.setText(f"{stats['cpu_percent']:.1f}%")
        
        self.ram_bar.setValue(int(stats["ram_percent"]))
        self.ram_label.setText(f"{stats['ram_used']:.1f} / {stats['ram_total']:.1f} GB")
        
        self.temp_label.setText(f"{stats['temp']:.1f}°C")
        if stats["temp"] > 80:
            self.temp_label.setStyleSheet("color: #ff5555;")
        else:
            self.temp_label.setStyleSheet("")

    def add_bot_card(self, name: str, desc: str) -> BotCard:
        card = BotCard(name, desc)
        self.cards_grid.addWidget(card)
        self.bot_cards[name] = card
        return card

    def append_log(self, bot_name: str, text: str):
        # Efficiently filter logs for the currently selected bot
        current_selection = self.terminal_label.text().split("[")[-1].replace("]", "")
        if current_selection == bot_name:
            # Move cursor to end and insert text to handle batched newlines correctly
            self.log_terminal.moveCursor(Qt.TextCursorMoveOperation.End)
            self.log_terminal.insertPlainText(text)
            
            # Auto-scroll to bottom
            self.log_terminal.verticalScrollBar().setValue(
                self.log_terminal.verticalScrollBar().maximum()
            )

    def select_bot_log(self, name: str):
        self.terminal_label.setText(f"ACTIVE_LOG_STREAM: [{name}]")
        self.log_terminal.clear()
        self.log_terminal.appendPlainText(f"--- LOG SESSION STARTED FOR {name} ---\n")
