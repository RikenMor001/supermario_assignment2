from PIL import Image, ImageDraw
from datetime import datetime
import time
import os


def generate_demo_image():
    os.makedirs("static", exist_ok=True)

    image = Image.new("RGB", (800, 450), "lightblue")
    draw = ImageDraw.Draw(image)

    draw.text((50, 50), "Super Mario Security Simulation", fill="black")
    draw.text((50, 100), "Synthetic test image", fill="black")
    draw.text((50, 150), str(datetime.now()), fill="black")

    image.save("static/demo.png")
    print("Synthetic image generated:", datetime.now())


if __name__ == "__main__":
    consent = input("Start periodic synthetic image demo? (y/n): ")

    if consent.lower() == "y":
        try:
            while True:
                generate_demo_image()
                time.sleep(30)
        except KeyboardInterrupt:
            print("Simulation stopped.")