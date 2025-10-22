import os
from datetime import datetime
try:
    from PIL import Image
except Exception:
    Image = None

def make_screenshot_path(prefix='screenshot', folder='screenshots'):
    os.makedirs(folder, exist_ok=True)
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    return os.path.join(folder, f"{prefix}_{ts}.png")

def save_full_screenshot(driver, folder='screenshots', prefix='screenshot'):
    path = make_screenshot_path(prefix, folder)
    driver.save_screenshot(path)
    return path

def crop_element_from_screenshot(driver, element, full_path, dest_path=None, padding=10):
    if Image is None:
        raise RuntimeError('Pillow is required for cropping element screenshots')
    if dest_path is None:
        dest_path = full_path.replace('.png', '_el.png')
    location = element.location_once_scrolled_into_view
    size = element.size
    left = int(location['x']) - padding
    top = int(location['y']) - padding
    right = left + int(size['width']) + padding*2
    bottom = top + int(size['height']) + padding*2
    img = Image.open(full_path)
    img = img.crop((left, top, right, bottom))
    img.save(dest_path)
    return dest_path
