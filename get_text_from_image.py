from PIL import Image
import pytesseract
from playwright.sync_api import sync_playwright


def capture_element_screenshot(url, selector_to_capture, button_selector, output_path):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False) 
        page = browser.new_page()
        page.goto(url, timeout=60000)

        try:
            button_locator = page.locator(button_selector)
            button_locator.click(timeout=20000) 
            page.wait_for_timeout(1000)
        except Exception:
            browser.close()
            return

        try:
            element_locator = page.locator(selector_to_capture)
            element_locator.wait_for(state="visible", timeout=20000) 
            element_locator.screenshot(path=output_path)
        except Exception:
            pass
        finally:
            browser.close()
            

def extract_text_from_image(image_path, lang='heb', preprocess=None, psm=6, oem=3):
    image = Image.open(image_path)
    if preprocess == 'gray':
        image = image.convert('L')
    elif preprocess == 'thresh':
        image = image.convert('L')
        image = image.point(lambda x: 0 if x < 128 else 255, mode='1')

    config = f"--oem {oem} --psm {psm}"
    return pytesseract.image_to_string(image, lang=lang, config=config).strip()
