import asyncio
from playwright.async_api import async_playwright

class SimpleBehaviorBot:
    def __init__(self):
        self.browser = None
        self.context = None
    
    async def start(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=False)
        self.context = await self.browser.new_context()
        print("✅ Бот инициализирован")
    
    async def visit_page(self, url: str):
        print(f"🌐 Посещаем страницу: {url}")
        page = await self.context.new_page()
        
        await page.goto(url)
        await page.wait_for_load_state('networkidle')
        
        # Простые действия
        await page.mouse.wheel(0, 300)  # Скролл
        await asyncio.sleep(1)
        
        # Кликаем по кнопке если есть
        buttons = await page.query_selector_all('button')
        if buttons:
            await buttons[0].click()
            await asyncio.sleep(0.5)
        
        # Делаем скриншот
        await page.screenshot(path=f'screenshot_{hash(url) % 1000}.png')
        
        await page.close()
        print(f"✅ Страница обработана: {url}")
    
    async def close(self):
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()
        print("✅ Бот завершил работу")

async def test_bot():
    bot = SimpleBehaviorBot()
    await bot.start()
    
    try:
        await bot.visit_page('http://localhost:8000')
        await asyncio.sleep(2)
        await bot.visit_page('http://localhost:8000/page2')
    finally:
        await bot.close()

if __name__ == "__main__":
    asyncio.run(test_bot())
