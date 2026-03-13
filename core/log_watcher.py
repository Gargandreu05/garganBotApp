import threading
import time
from collections import deque
from PyQt6.QtCore import QObject, pyqtSignal, QTimer
from typing import Dict, List

class LogWatcher(QObject):
    """
    Thread-safe Log Watcher that batches high-frequency log updates.
    Can be used to monitor stdout from QProcess or read from a shared log file.
    """
    logs_ready = pyqtSignal(str, str)  # (bot_name, batched_text)

    def __init__(self, bot_name: str, batch_interval_ms: int = 100):
        super().__init__()
        self.bot_name = bot_name
        self._buffer = deque()
        self._lock = threading.Lock()
        
        # Timer to flush the buffer to the UI at a fixed interval
        self._flush_timer = QTimer()
        self._flush_timer.timeout.connect(self._flush_buffer)
        self._flush_timer.start(batch_interval_ms)

    def push_log(self, text: str):
        """
        Thread-safe method to add new log content to the buffer.
        """
        if not text:
            return
        with self._lock:
            self._buffer.append(text)

    def _flush_buffer(self):
        """
        Emits the accumulated logs and clears the buffer.
        Triggered by the QTimer on the UI thread.
        """
        if not self._buffer:
            return

        with self._lock:
            # Join all pending logs into a single string for efficient UI update
            batched_content = "".join(self._buffer)
            self._buffer.clear()

        if batched_content:
            self.logs_ready.emit(self.bot_name, batched_content)

    def stop(self):
        """
        Stops the flush timer.
        """
        self._flush_timer.stop()

class FileLogWatcher(LogWatcher):
    """
    Specifically for C++ bots that log to a file. 
    Follows the tail -f pattern in a separate thread.
    """
    def __init__(self, bot_name: str, file_path: str, batch_interval_ms: int = 100):
        super().__init__(bot_name, batch_interval_ms)
        self.file_path = file_path
        self._stop_event = threading.Event()
        self._thread = threading.Thread(
            target=self._watch_file, 
            name=f"Watcher-{bot_name}", 
            daemon=True
        )
        self._thread.start()

    def _watch_file(self):
        """
        Threaded file reader that pushes new lines to the batch buffer.
        """
        try:
            with open(self.file_path, "r", encoding="utf-8", errors="replace") as f:
                # Move to the end of the file to only capture new logs
                f.seek(0, 2)
                while not self._stop_event.is_set():
                    line = f.readline()
                    if line:
                        self.push_log(line)
                    else:
                        # Small sleep to prevent high CPU usage when file is idle
                        time.sleep(0.05)
        except Exception as e:
            self.push_log(f"\n[SYSTEM_ERROR] LogWatcher failed to read {self.file_path}: {e}\n")

    def stop(self):
        """
        Signals the thread to stop and cleans up timer.
        """
        self._stop_event.set()
        super().stop()
