#!/usr/bin/env python3
"""
Quantum Behavior Framework 2026
Основной файл запуска продвинутой системы
"""

import asyncio
import sys
from pathlib import Path

# Добавляем путь к src
sys.path.insert(0, str(Path(__file__).parent / "src"))

async def main():
    print("="*60)
    print("🚀 QUANTUM BEHAVIOR ANALYTICS PLATFORM")
    print("="*60)
    
    print("\nДоступные режимы работы:")
    print("1. 🧪 Тест анализатора поведения")
    print("2. 🤖 Демо интеллектуального бота")
    print("3. 🌐 Полный анализ сайта (с БД)")
    print("4. 📊 Быстрая проверка системы")
    print("5. 🌐 Запуск веб-интерфейса")
    print("6. 📈 Просмотр статистики БД")
    
    try:
        choice = input("\nВыберите режим (1-6): ").strip()
        
        if choice == "1":
            from src.core.behavior_analyzer import test_analyzer
            await test_analyzer()
            
        elif choice == "2":
            from src.modules.intelligent_bot import demo
            await demo()
            
        elif choice == "3":
            from src.core.quantum_system_v2_fixed import main_demo
            await main_demo()
            
        elif choice == "4":
            await quick_test()
            
        elif choice == "5":
            await start_web_interface()
            
        elif choice == "6":
            await show_database_stats()
            
        else:
            print("❌ Неверный выбор. Запускаю демо...")
            from src.core.quantum_system_v2_fixed import main_demo
            await main_demo()
    
    except KeyboardInterrupt:
        print("\n\n⏹️  Работа прервана пользователем")
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

async def quick_test():
    """Быстрая проверка системы"""
    print("\n⚡ Быстрая проверка системы...")
    
    # Проверяем импорты
    try:
        from src.modules.intelligent_bot import IntelligentBot
        from src.core.behavior_analyzer import AdvancedBehaviorAnalyzer
        from src.core.database import init_database
        print("✅ Все модули загружены")
    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        return
    
    # Инициализация БД
    init_database()
    
    # Создаём простой тест
    analyzer = AdvancedBehaviorAnalyzer()
    
    test_data = {
        'url': 'http://test.com',
        'timestamp': '2026-01-01T12:00:00',
        'session_duration': 45.5,
        'scroll_depth_percent': 78.3,
        'clicks_count': 6,
        'mouse_movements': 34,
        'pages_viewed': 3,
        'bounce': False,
        'actions': ['load', 'scroll', 'click', 'scroll', 'click', 'navigate'],
        'quantum_hash': 'test_hash'
    }
    
    result = analyzer.analyze_session(test_data)
    print(f"📊 Тест анализатора: Оценка {result['metrics']['behavior_score']}/100")
    print(f"   Тип: {result['metrics']['behavior_type']}")
    print(f"   Подпись: {result['quantum']['signature'][:24]}...")
    
    print("\n✅ Система работает корректно!")

async def start_web_interface():
    """Запуск веб-интерфейса"""
    print("\n🌐 Запуск веб-интерфейса...")
    
    import subprocess
    import webbrowser
    import time
    
    # Запускаем в отдельном процессе
    proc = subprocess.Popen([sys.executable, "web_app.py"])
    
    print("⏳ Запуск сервера...")
    time.sleep(3)
    
    # Открываем браузер
    webbrowser.open("http://localhost:8001")
    
    print("✅ Веб-интерфейс запущен")
    print("🌐 Откройте в браузере: http://localhost:8001")
    print("🛑 Для остановки нажмите Ctrl+C в этом окне")
    
    try:
        proc.wait()
    except KeyboardInterrupt:
        proc.terminate()
        print("\n👋 Веб-интерфейс остановлен")

async def show_database_stats():
    """Показать статистику базы данных"""
    from src.core.database import get_session_statistics, get_recent_reports
    
    print("\n🗄️  Статистика базы данных")
    print("="*40)
    
    stats = get_session_statistics(7)
    reports = get_recent_reports(5)
    
    print(f"📊 Общая статистика за 7 дней:")
    print(f"   Всего сессий: {stats['total_sessions']}")
    print(f"   Средняя оценка: {stats['avg_behavior_score']}")
    print(f"   Средняя длительность: {stats['avg_session_duration']:.1f} сек")
    print(f"   Распределение паттернов: {stats['pattern_distribution']}")
    
    print(f"\n📋 Последние отчёты ({len(reports)}):")
    for report in reports:
        print(f"   • {report['report_id']}: {report['url']} - {report['site_rating']}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Завершение работы")
