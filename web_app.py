#!/usr/bin/env python3
"""
Запуск веб-интерфейса Quantum Behavior Analytics
"""

import uvicorn
import sys
from pathlib import Path

# Добавляем путь к src
sys.path.insert(0, str(Path(__file__).parent / "src"))

if __name__ == "__main__":
    print("🌐 Запуск веб-интерфейса Quantum Behavior Analytics...")
    print("📊 API будет доступен по адресу: http://localhost:8000")
    print("📈 Веб-интерфейс: http://localhost:8000")
    print("🛑 Для остановки нажмите Ctrl+C\n")
    
    uvicorn.run(
        "src.api.web_interface:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info"
    )
