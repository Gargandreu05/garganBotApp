import sys
from PyQt6.QtWidgets import QApplication
from ui.dashboard import Dashboard
from styles import CYBERPUNK_QSS
from core.monitor import StatsWorker
from core.manager import BotManager

def main():
    app = QApplication(sys.argv)
    
    # 1. Apply Cyberpunk Theme
    app.setStyleSheet(CYBERPUNK_QSS)
    
    # 2. Init Logic Components
    bot_manager = BotManager()
    stats_worker = StatsWorker(interval=1.0)
    
    # 3. Create main window
    window = Dashboard()
    
    # 4. Configure Bots
    # Note: Command and Args depend on environment. Using placeholders.
    bots_config = [
        {
            "name": "GarganDeFi",
            "desc": "Solana Liquidity & Pool Scanner. Autonomous trading and memecoin analytics.",
            "cmd": "python",
            "args": ["-u", "-c", "import time; import sys; [print(f'DeFi Tick {i}') or sys.stdout.flush() or time.sleep(2) for i in range(100)]"]
        },
        {
            "name": "GarganSurebet",
            "desc": "Cross-exchange Sports Arbitrage. High-speed odds calculation and hedging.",
            "cmd": "python",
            "args": ["-u", "-c", "import time; import sys; [print(f'Surebet Scan {i}') or sys.stdout.flush() or time.sleep(1) for i in range(200)]"]
        }
    ]

    for config in bots_config:
        name = config["name"]
        card = window.add_bot_card(name, config["desc"])
        
        # Connect Card signals to Manager
        card.start_clicked.connect(lambda n=name, c=config: bot_manager.start_bot(n, c["cmd"], c["args"]))
        card.stop_clicked.connect(lambda n=name: bot_manager.stop_bot(n))
        card.view_logs_clicked.connect(lambda n=name: window.select_bot_log(n))

    # 5. Connect Manager Signals to UI
    bot_manager.log_received.connect(window.append_log)
    bot_manager.status_changed.connect(lambda name, status: window.bot_cards[name].set_status(status))
    
    # 6. Connect Hardware Stats
    stats_worker.stats_updated.connect(window.update_stats)
    
    # Start threads
    stats_worker.start()
    
    window.show()
    
    # Cleanup on exit
    exit_code = app.exec()
    stats_worker.stop()
    sys.exit(exit_code)

if __name__ == "__main__":
    main()
