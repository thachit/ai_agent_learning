
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        # Khởi chạy trình duyệt Chromium ẩn (headless)
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Truy cập trang web
        await page.goto('https://vnexpress.net/nhieu-chu-tro-lo-lo-neu-thu-tien-dien-dung-gia-quy-dinh-5071123.html')

        # Trích xuất tiêu đề trang
        content = await page.content()
        print(f"Tiêu đề trang: {content}")

        await browser.close()

# Thực thi hàm bất đồng bộ
asyncio.run(main())