import os
from datetime import datetime

def take_screenshot(driver):

    folder = "reports/screenshots"

    if not os.path.exists(folder):
        os.makedirs(folder)

    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"

    driver.save_screenshot(f"{folder}/{filename}")