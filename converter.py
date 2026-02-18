import os
from PIL import Image
import pillow_heif

# Register HEIF opener
pillow_heif.register_heif_opener()

def convert_images(folder_path, callback=None):
    """
    Converts all images in the specified folder to PNG format.
    
    Args:
        folder_path (str): The path to the folder containing images.
        callback (function): A callback function that accepts (current, total, filename).
    """
    if not os.path.isdir(folder_path):
        raise ValueError("Invalid folder path")

    files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    image_extensions = {'.jpg', '.jpeg', '.bmp', '.gif', '.tiff', '.webp', '.heic', '.heif'}
    images_to_convert = [f for f in files if os.path.splitext(f)[1].lower() in image_extensions]
    
    total_images = len(images_to_convert)
    
    for i, filename in enumerate(images_to_convert):
        try:
            full_path = os.path.join(folder_path, filename)
            img = Image.open(full_path)
            
            # Create new filename with .png extension
            file_root = os.path.splitext(filename)[0]
            new_filename = f"{file_root}.png"
            new_path = os.path.join(folder_path, new_filename)
            
            img.save(new_path, 'PNG')
            
            if callback:
                callback(i + 1, total_images, filename)
                
        except Exception as e:
            print(f"Error converting {filename}: {e}")
            # Continue with other files even if one fails
