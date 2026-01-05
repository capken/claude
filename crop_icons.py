from PIL import Image
import sys

def crop_icons(input_image_path):
    """Crop the image into 4 separate icon images"""
    # Open the image
    img = Image.open(input_image_path)
    width, height = img.size

    # Calculate the midpoints
    mid_x = width // 2
    mid_y = height // 2

    # Define crop coordinates for each quadrant
    # (left, upper, right, lower)
    crops = {
        'icon_1_map_compass.png': (0, 0, mid_x, mid_y),          # Top left
        'icon_2_chart_growth.png': (mid_x, 0, width, mid_y),     # Top right
        'icon_3_target.png': (0, mid_y, mid_x, height),          # Bottom left
        'icon_4_hierarchy.png': (mid_x, mid_y, width, height)    # Bottom right
    }

    # Crop and save each icon
    for filename, coords in crops.items():
        cropped = img.crop(coords)
        cropped.save(filename)
        print(f"Saved: {filename}")

    print(f"\nSuccessfully cropped image into {len(crops)} icons!")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python crop_icons.py <input_image_path>")
        sys.exit(1)

    crop_icons(sys.argv[1])
