from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    
    # Navigate to the SDD trial.2 page (adjust URL as needed)
    page.goto("https://2study.ai", wait_until="networkidle")
    page.wait_for_timeout(2000)
    
    # Find the banner image by src
    img = page.locator('img[src*="1200x375.sdd"]')
    if img.count() > 0:
        box = img.bounding_box()
        natural_w = img.get_attribute("width")
        natural_h = img.get_attribute("height")
        print(f"=== Banner Image Rendered Size ===")
        print(f"Natural (declared): {natural_w} x {natural_h} px")
        if box:
            print(f"Rendered:         {box['width']:.1f} x {box['height']:.1f} px")
            print(f"Position:         x={box['x']:.1f}, y={box['y']:.1f}")
        else:
            print("Image found but not visible in viewport.")
        
        # Also screenshot for visual reference
        img.screenshot(path="/tmp/banner_screenshot.png")
        print("Screenshot saved: /tmp/banner_screenshot.png")
    else:
        # Try finding any SDD-related page/image
        all_imgs = page.locator('img[src*="sdd"]')
        print(f"SDD images found on homepage: {all_imgs.count()}")
        page.screenshot(path="/tmp/homepage.png")
        print("Homepage screenshot saved: /tmp/homepage.png")
    
    browser.close()
