import random

DELIMITER = '1111111111111110'


# Convert bytes → binary string
def bytes_to_binary(data):
    return ''.join(format(byte, '08b') for byte in data)


# Convert binary → bytes
def binary_to_bytes(binary):
    byte_list = [binary[i:i+8] for i in range(0, len(binary), 8)]
    return bytes([int(b, 2) for b in byte_list])


# Add delimiter to binary data
def add_delimiter(binary_data):
    return binary_data + DELIMITER


# Remove delimiter
def remove_delimiter(binary_data):
    end_index = binary_data.find(DELIMITER)
    if end_index != -1:
        return binary_data[:end_index]
    return None


# Generate randomized pixel indices
def get_random_indices(length, seed):
    random.seed(seed)
    indices = list(range(length))
    random.shuffle(indices)
    return indices