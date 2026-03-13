import time
import psutil
from PyQt6.QtCore import QThread, pyqtSignal
from typing import Dict, Any

class StatsWorker(QThread):
    \"\"\"
    Worker thread to fetch hardware metrics periodically using psutil.
    Emits a signal with system stats to be consumed by the UI.
    \"\"\"
    stats_updated = pyqtSignal(dict)

    def __init__(self, interval: float = 1.0):
        super().__init__()
        self.interval = interval
        self._running = True

    def run(self):
        while self._running:
            try:
                # Collect system stats
                stats = {
                    "cpu_percent": psutil.cpu_percent(interval=None),
                    "ram_percent": psutil.virtual_memory().percent,
                    "ram_used": psutil.virtual_memory().used / (1024**3),  # GB
                    "ram_total": psutil.virtual_memory().total / (1024**3), # GB
                }

                # Try to get temperature (Linux specific mostly)
                try:
                    temps = psutil.sensors_temperatures()
                    if 'coretemp' in temps:
                        stats["temp"] = temps['coretemp'][0].current
                    elif 'cpu_thermal' in temps:
                        stats["temp"] = temps['cpu_thermal'][0].current
                    else:
                        stats["temp"] = 0.0
                except (AttributeError, KeyError):
                    stats["temp"] = 0.0

                self.stats_updated.emit(stats)
            except Exception as e:
                print(f"StatsWorker Error: {e}")
            
            time.sleep(self.interval)

    def stop(self):
        self._running = False
        self.quit()
        self.wait()
