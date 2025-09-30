import asyncio
from playwright.async_api import async_playwright

async def inspect_tgdd_form():
    """Inspect the actual TGDD form to find correct selectors"""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)  # Visible browser
        page = await browser.new_page()
        
        # Go to warranty page
        await page.goto('https://www.thegioididong.com/bao-hanh', wait_until='networkidle')
        await page.wait_for_timeout(3000)
        
        print("=== FORM INSPECTION ===")
        
        # Look for "Tra theo mã IMEI" option
        imei_options = await page.query_selector_all('input[type="radio"], label, .radio')
        print(f"Found {len(imei_options)} potential radio/option elements")
        
        # Look for input fields
        inputs = await page.query_selector_all('input[type="text"], input[name*="phone"], input[name*="imei"], input[placeholder*="imei"], input[placeholder*="điện thoại"]')
        print(f"Found {len(inputs)} potential input fields")
        
        for i, inp in enumerate(inputs):
            placeholder = await inp.get_attribute('placeholder')
            name = await inp.get_attribute('name')
            id_attr = await inp.get_attribute('id')
            print(f"Input {i+1}: name='{name}', id='{id_attr}', placeholder='{placeholder}'")
        
        # Look for submit buttons
        buttons = await page.query_selector_all('button, input[type="submit"], .btn')
        print(f"Found {len(buttons)} potential buttons")
        
        for i, btn in enumerate(buttons):
            text = await btn.text_content()
            value = await btn.get_attribute('value')
            onclick = await btn.get_attribute('onclick')
            print(f"Button {i+1}: text='{text}', value='{value}', onclick='{onclick}'")
        
        # Let page stay open for manual inspection
        print("Browser will stay open for 30 seconds for manual inspection...")
        await page.wait_for_timeout(30000)
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(inspect_tgdd_form())