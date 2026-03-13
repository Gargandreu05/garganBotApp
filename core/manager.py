from PyQt6.QtCore import QProcess, QObject, pyqtSignal
from core.log_watcher import LogWatcher
from typing import Dict, Optional

class BotManager(QObject):
    """
    Manages external bot processes and captures their output with batching.
    """
    log_received = pyqtSignal(str, str)  # (bot_name, log_line)
    status_changed = pyqtSignal(str, str) # (bot_name, status)

    def __init__(self):
        super().__init__()
        self.processes: Dict[str, QProcess] = {}
        self.watchers: Dict[str, LogWatcher] = {}

    def start_bot(self, name: str, command: str, args: list[str]):
        if name in self.processes and self.processes[name].state() != QProcess.ProcessState.NotRunning:
            return

        # Initialize LogWatcher for this bot
        watcher = LogWatcher(name, batch_interval_ms=100)
        watcher.logs_ready.connect(self.log_received.emit)
        self.watchers[name] = watcher

        process = QProcess()
        process.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
        
        # Connect signals
        process.readyReadStandardOutput.connect(lambda: self._handle_output(name))
        process.started.connect(lambda: self.status_changed.emit(name, "Active"))
        process.finished.connect(lambda: self._handle_finished(name))
        
        process.start(command, args)
        self.processes[name] = process

    def stop_bot(self, name: str):
        if name in self.processes:
            self.processes[name].terminate()
            if not self.processes[name].waitForFinished(3000):
                self.processes[name].kill()

    def _handle_output(self, name: str):
        process = self.processes.get(name)
        watcher = self.watchers.get(name)
        if process and watcher:
            data = process.readAllStandardOutput().data().decode("utf-8", errors="replace")
            watcher.push_log(data)

    def _handle_finished(self, name: str):
        self.status_changed.emit(name, "Inactive")
        if name in self.watchers:
            self.watchers[name].stop()

    def get_status(self, name: str) -> str:
        if name not in self.processes:
            return "Inactive"
        state = self.processes[name].state()
        if state == QProcess.ProcessState.Running:
            return "Active"
        elif state == QProcess.ProcessState.Starting:
            return "Starting"
        return "Inactive"
