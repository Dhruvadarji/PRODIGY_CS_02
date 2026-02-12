from PIL import Image

# Encrypt image using XOR operation
def encrypt_image(input_path, output_path, key):
    img = Image.open(input_path)
    pixels = img.load()

    for i in range(img.size[0]):       # width
        for j in range(img.size[1]):   # height
            r, g, b = pixels[i, j]
            pixels[i, j] = (r ^ key, g ^ key, b ^ key)

    img.save(output_path)
    print(f"Image encrypted and saved as {output_path}")

# Decrypt image (same XOR operation with same key)
def decrypt_image(input_path, output_path, key):
    img = Image.open(input_path)
    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):
            r, g, b = pixels[i, j]
            pixels[i, j] = (r ^ key, g ^ key, b ^ key)

    img.save(output_path)
    print(f"Image decrypted and saved as {output_path}")


# --- Main Program ---
print("=== Image Encryption Tool ===")
choice = input("Do you want to (E)ncrypt or (D)ecrypt? ").lower()
input_file = input("Enter input image path: ")
output_file = input("Enter output image path: ")
key = int(input("Enter numeric key (e.g., 123): "))

if choice == 'e':
    encrypt_image(input_file, output_file, key)
elif choice == 'd':
    decrypt_image(input_file, output_file, key)
else:
    print("Invalid choice! Please enter E or D.")