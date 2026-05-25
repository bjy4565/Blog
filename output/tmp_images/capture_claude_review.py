from playwright.sync_api import sync_playwright
import os

BASE = r"c:\Users\bjy45\OneDrive\바탕 화면\blog\output\tmp_images"
OUT  = r"c:\Users\bjy45\OneDrive\바탕 화면\blog\output\Claude 사용 후기\images"
os.makedirs(OUT, exist_ok=True)

def capture(html_file, png_file, width, height):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": width, "height": height})
        # file:/// URL — 백슬래시를 슬래시로 변환
        url = "file:///" + html_file.replace("\\", "/")
        page.goto(url)
        page.wait_for_timeout(2000)
        page.screenshot(
            path=png_file,
            full_page=False,
            clip={"x": 0, "y": 0, "width": width, "height": height}
        )
        browser.close()
        print(f"  저장: {png_file}")

print("이미지 캡처 시작...")
capture(f"{BASE}/thumbnail.html", f"{OUT}/thumbnail.png", 1080, 1080)
capture(f"{BASE}/body-1.html",    f"{OUT}/body-1.png",    1200, 500)
capture(f"{BASE}/body-2.html",    f"{OUT}/body-2.png",    1200, 500)
capture(f"{BASE}/body-3.html",    f"{OUT}/body-3.png",    1200, 600)
capture(f"{BASE}/body-4.html",    f"{OUT}/body-4.png",    1200, 600)
print("캡처 완료")
