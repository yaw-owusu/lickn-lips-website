from PIL import Image, ImageDraw
import os

img_dir = r"c:\Users\dell\Desktop\new project\images"
os.makedirs(img_dir, exist_ok=True)

products = {
    "vanilla": {"color": (243, 229, 171), "label": "Vanilla Bean"},
    "strawberry": {"color": (255, 105, 180), "label": "Strawberry"},
    "chocolate": {"color": (139, 69, 19), "label": "Chocolate"},
    "caramel": {"color": (218, 165, 32), "label": "Caramel"},
    "pistachio": {"color": (147, 197, 114), "label": "Pistachio"},
    "mint": {"color": (152, 251, 152), "label": "Mint Chip"},
    "popcorn-caramel": {"color": (255, 215, 0), "label": "Caramel Popcorn"},
    "popcorn-cheese": {"color": (255, 179, 71), "label": "Cheese Popcorn"},
}

for name, props in products.items():
    img = Image.new('RGB', (400, 300), color=props['color'])
    draw = ImageDraw.Draw(img)
    text = props['label']
    bbox = draw.textbbox((0, 0), text)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    x = (400 - text_width) // 2
    y = (300 - text_height) // 2
    draw.text((x, y), text, fill='white')
    img.save(os.path.join(img_dir, f"{name}.jpg"))
    print(f"Created {name}.jpg")

# Create hero image
img = Image.new('RGB', (1200, 500), color=(135, 206, 235))
draw = ImageDraw.Draw(img)
text = "Scoop & Pop\nHandmade Ice Cream & Popcorn"
bbox = draw.textbbox((0, 0), text)
text_width = bbox[2] - bbox[0]
text_height = bbox[3] - bbox[1]
x = (1200 - text_width) // 2
y = (500 - text_height) // 2
draw.text((x, y), text, fill='white')
img.save(os.path.join(img_dir, "hero.jpg"))
print("Created hero.jpg")
