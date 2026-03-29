from PIL import Image
from stego.utils import binary_to_bytes, remove_delimiter, get_random_indices
def decode(image_path, seed=123):
    img = Image.open(image_path)
    pixels = list(img.getdata())

    indices = get_random_indices(len(pixels), seed)

    binary = ""

    for i in indices:
        pixel = pixels[i]
        for j in range(3):
            binary += str(pixel[j] & 1)

    binary = remove_delimiter(binary)
    if binary is None:
        return None

    return binary_to_bytes(binary)