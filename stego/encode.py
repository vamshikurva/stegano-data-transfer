from PIL import Image
from stego.utils import bytes_to_binary, add_delimiter, get_random_indices

def encode(image_path, output_path, data, seed=123):
    img = Image.open(image_path)
    pixels = list(img.getdata())

    binary =add_delimiter(bytes_to_binary(data))
    
    indices = get_random_indices(len(pixels), seed)

    data_index = 0

    for i in indices:
        pixel = list(pixels[i])
        for j in range(3):
            if data_index < len(binary):
                pixel[j] = pixel[j] & ~1 | int(binary[data_index])
                data_index += 1
        pixels[i] = tuple(pixel)

        if data_index >= len(binary):
            break

    img.putdata(pixels)
    img.save(output_path)