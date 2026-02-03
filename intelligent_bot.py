"""
Интеллектуальный бот с разными паттернами поведения
"""

import asyncio
import random
from datetime import datetime
from typing import Dict, List, Optional
from playwright.async_api import async_playwright, Page

class BehaviorPattern:
    """Класс паттернов поведения"""
    
    @staticmethod
    async def bounce_behavior(page: Page) -> Dict:
        """Паттерн: Быстрый отказ"""
        actions = ['page_load']
        
        # Случайный короткий скролл
        if random.random() > 0.3:
            scroll = random.randint(50, 200)
            await page.mouse.wheel(0, scroll)
            actions.append(f'scroll_{scroll}')
            await asyncio.sleep(random.uniform(0.3, 1.2))
        
        return {
            'pattern': 'bounce',
            'actions': actions,
            'duration': random.uniform(2, 8)
        }
    
    @staticmethod
    async def reader_behavior(page: Page) -> Dict:
        """Паттерн: Активный читатель"""
        actions = ['page_load']
        total_scroll = 0
        
        # Медленное чтение со скроллом
        for i in range(random.randint(3, 8)):
            scroll = random.randint(100, 300)
            await page.mouse.wheel(0, scroll)
            total_scroll += scroll
            actions.append(f'read_scroll_{scroll}')
            
            # Пауза для чтения
            await asyncio.sleep(random.uniform(1.5, 4.0))
        
        # Иногда кликаем по ссылкам
        if random.random() > 0.5:
            links = await page.query_selector_all('a')
            if links:
                link = random.choice(links)
                await link.click()
                actions.append('click_link')
                await asyncio.sleep(random.uniform(2, 5))
        
        return {
            'pattern': 'reader',
            'actions': actions,
            'duration': random.uniform(20, 60),
            'total_scroll': total_scroll
        }
    
    @staticmethod
    async def explorer_behavior(page: Page) -> Dict:
        """Паттерн: Исследователь"""
        actions = ['page_load']
        
        # Активное взаимодействие
        for i in range(random.randint(5, 12)):
            action_type = random.choice(['scroll', 'click', 'hover', 'pause'])
            
            if action_type == 'scroll':
                scroll = random.randint(50, 400)
                await page.mouse.wheel(0, scroll)
                actions.append(f'scroll_{scroll}')
                await asyncio.sleep(random.uniform(0.5, 1.5))
            
            elif action_type == 'click':
                clickables = await page.query_selector_all('a, button, [onclick]')
                if clickables:
                    element = random.choice(clickables)
                    await element.click()
                    actions.append('click_element')
                    await asyncio.sleep(random.uniform(1, 3))
            
            elif action_type == 'hover':
                elements = await page.query_selector_all('a, img, [title]')
                if elements:
                    element = random.choice(elements)
                    await element.hover()
                    actions.append('hover')
                    await asyncio.sleep(random.uniform(0.5, 2))
            
            else:  # pause
                pause_time = random.uniform(1, 4)
                await asyncio.sleep(pause_time)
                actions.append(f'pause_{pause_time:.1f}s')
        
        return {
            'pattern': 'explorer',
            'actions': actions,
            'duration': random.uniform(30, 90)
        }

class IntelligentBot:
    def __init__(self, name: str = "QuantumBot"):
        self.name = name
        self.playwright = None
        self.browser = None
        self.context = None
        self.sessions_history = []
        
    async def start(self, headless: bool = False):
        """Запуск бота"""
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(
            headless=headless,
            args=['--disable-blink-features=AutomationControlled']
        )
        
        # Случайные параметры браузера
        self.context = await self.browser.new_context(
            viewport={'width': random.randint(1200, 1920), 
                     'height': random.randint(800, 1080)},
            user_agent=random.choice([
                'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
            ])
        )
        
        print(f"✅ {self.name} запущен")
        return self
    
    async def simulate_session(self, url: str, pattern: Optional[str] = None) -> Dict:
        """Симуляция сессии с выбранным паттерном"""
        print(f"🎭 {self.name} начинает сессию на {url}")
        
        page = await self.context.new_page()
        start_time = datetime.now()
        
        try:
            # Переход на страницу
            await page.goto(url, wait_until='networkidle')
            await asyncio.sleep(random.uniform(1, 3))
            
            # Выбор паттерна если не указан
            if not pattern:
                patterns = ['bounce', 'reader', 'explorer']
                weights = [0.2, 0.4, 0.4]  # Вероятности
                pattern = random.choices(patterns, weights=weights)[0]
            
            # Выполнение паттерна
            if pattern == 'bounce':
                result = await BehaviorPattern.bounce_behavior(page)
            elif pattern == 'reader':
                result = await BehaviorPattern.reader_behavior(page)
            else:  # explorer
                result = await BehaviorPattern.explorer_behavior(page)
            
            # Сбор метрик
            session_duration = (datetime.now() - start_time).total_seconds()
            
            # Оценка глубины скролла
            scroll_depth = await page.evaluate("""
                () => {
                    const scrollHeight = document.documentElement.scrollHeight;
                    const clientHeight = document.documentElement.clientHeight;
                    const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
                    return (scrollTop + clientHeight) / scrollHeight * 100;
                }
            """)
            
            session_data = {
                'url': url,
                'pattern': pattern,
                'timestamp': start_time.isoformat(),
                'duration': session_duration,
                'scroll_depth': round(scroll_depth, 1),
                'actions': result['actions'],
                'actions_count': len(result['actions']),
                'user_agent': await page.evaluate("navigator.userAgent"),
                'bounce': pattern == 'bounce'
            }
            
            self.sessions_history.append(session_data)
            print(f"✅ Сессия завершена: {pattern}, {session_duration:.1f} сек")
            
            return session_data
            
        except Exception as e:
            print(f"❌ Ошибка в сессии: {e}")
            return {'error': str(e)}
        
        finally:
            await page.close()
    
    async def simulate_multiple_sessions(self, url: str, count: int = 3) -> List[Dict]:
        """Симуляция нескольких сессий"""
        sessions = []
        
        for i in range(count):
            print(f"\n📊 Сессия {i + 1}/{count}")
            
            # Пауза между сессиями
            if i > 0:
                pause = random.randint(5, 30)
                print(f"⏸️  Пауза {pause} сек...")
                await asyncio.sleep(pause)
            
            session = await self.simulate_session(url)
            sessions.append(session)
        
        return sessions
    
    async def close(self):
        """Завершение работы бота"""
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()
        print(f"👋 {self.name} завершил работу")
    
    def get_statistics(self) -> Dict:
        """Статистика по всем сессиям"""
        if not self.sessions_history:
            return {}
        
        return {
            'total_sessions': len(self.sessions_history),
            'patterns_distribution': {
                'bounce': sum(1 for s in self.sessions_history if s.get('pattern') == 'bounce'),
                'reader': sum(1 for s in self.sessions_history if s.get('pattern') == 'reader'),
                'explorer': sum(1 for s in self.sessions_history if s.get('pattern') == 'explorer')
            },
            'avg_duration': sum(s.get('duration', 0) for s in self.sessions_history) / len(self.sessions_history),
            'avg_scroll': sum(s.get('scroll_depth', 0) for s in self.sessions_history) / len(self.sessions_history)
        }

async def demo():
    """Демонстрация работы бота"""
    bot = IntelligentBot("DemoBot")
    
    try:
        await bot.start(headless=False)
        
        # Симуляция разных сессий
        print("\n" + "="*50)
        print("🤖 ДЕМОНСТРАЦИЯ ИНТЕЛЛЕКТУАЛЬНОГО БОТА")
        print("="*50)
        
        sessions = await bot.simulate_multiple_sessions(
            url='http://localhost:8000',
            count=3
        )
        
        # Статистика
        stats = bot.get_statistics()
        print(f"\n📈 Статистика:")
        print(f"  Всего сессий: {stats['total_sessions']}")
        print(f"  Распределение паттернов: {stats['patterns_distribution']}")
        print(f"  Средняя длительность: {stats['avg_duration']:.1f} сек")
        print(f"  Средняя глубина скролла: {stats['avg_scroll']:.1f}%")
        
        return bot
        
    finally:
        await bot.close()

if __name__ == "__main__":
    asyncio.run(demo())
