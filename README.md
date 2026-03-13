# GarganTech Command Center 🧬

High-performance Desktop application for the management and monitoring of GarganTech financial bots (DeFi & Sports Arbitrage).

## 🏙️ Core Aesthetic: Hardcore Cyberpunk
The interface uses a signature palette of **Deep Blacks** (#050505), **Dark Grays** (#0d0d0d), and **Neon Purple/Lila** accents (#7d2ae8, #b388ff). 

## 🏗️ Architecture Overview
Designed with modularity and resource efficiency in mind:
- **`main.py`**: Entry point. Bootstraps the PyQt6 application and coordinates signals between core logic and UI.
- **`styles.py`**: Centralized QSS theme with advanced visual effects (linear gradients, glowing borders, custom scrollbars).
- **`core/`**:
  - `monitor.py`: Hardware watchdog. Uses `psutil` in a dedicated `QThread` to prevent UI freezing.
  - `manager.py`: Process orchestration. Uses `QProcess` to manage external binaries (Python/C++) asynchronously.
- **`ui/`**: 
  - `dashboard.py`: Main layout containing the Hardware Sidebar and the Log Terminal.
  - `widgets/`: Modular UI components like the `BotCard`.

## 🚀 Getting Started

### 1. Requirements
Ensure you have Python 3.10+ installed.

```powershell
pip install -r requirements.txt
```

### 2. Execution
```powershell
python main.py
```

## 🛠️ Customization
To add a new bot to the command center, simply append its configuration in `main.py`:
```python
bots_config = [
    {
        "name": "NewBot",
        "desc": "Description...",
        "cmd": "./path/to/binary",
        "args": ["--arg1", "val1"]
    }
]
```

---
*Created for the GarganTech Ecosystem. Optimized for Ubuntu/Linux.*
