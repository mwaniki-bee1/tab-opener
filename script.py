import random
import time
import webbrowser

websites = [
    "https://www.google.com",
    "https://www.instagram.com",
    "https://www.youtube.com",
    "https://www.twitter.com",
]

while True:
    for url in random.sample(websites, len(websites)):
        webbrowser.open_new_tab(url)
        time.sleep(0.5)

    # A different number gives a fresh picture instead of a cached one
    picture_url = f"https://picsum.photos/800/600?random={random.randint(1, 100000)}"
    webbrowser.open_new_tab(picture_url)
    time.sleep(2)  # Short pause between rounds