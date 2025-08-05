from PIL import Image
import numpy as np

def encrypt_image(input_path, output_path, key=127):
    img = Image.open(input_path)
    img_array = np.array(img)
    encrypted_array = img_array ^ key
    encrypted_array[[0, -1], :] = encrypted_array[[-1, 0], :]
    encrypted_img = Image.fromarray(encrypted_array)
    encrypted_img.save(output_path)

def decrypt_image(input_path, output_path, key=127):
    encrypt_image(input_path, output_path, key)

encrypt_image('input.jpeg', 'encrypted.png', key=123)
decrypt_image('encrypted.png', 'decrypted.png', key=123)
