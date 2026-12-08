import cv2
import numpy as np
import matplotlib.pyplot as plt


# -----------------------------------
# 1. Logistic Map
# -----------------------------------

def logistic_map(x0, r, size):

    seq = np.zeros(size)

    seq[0] = x0

    for i in range(1, size):
        seq[i] = r * seq[i - 1] * (1 - seq[i - 1])

    # Convert chaotic values to 0-255
    seq = np.floor(seq * 256).astype(np.uint8)

    return seq


# -----------------------------------
# 2. Encryption / Decryption
# -----------------------------------

def encrypt_decrypt_image(image, key_x0, key_r):

    h, w = image.shape

    size = h * w

    # Generate chaotic sequence
    chaotic_seq = logistic_map(key_x0, key_r, size)

    # Reshape chaotic sequence
    chaotic_seq = chaotic_seq.reshape(h, w)

    # XOR operation
    encrypted = cv2.bitwise_xor(image, chaotic_seq)

    return encrypted


# -----------------------------------
# 3. Load Image
# -----------------------------------

image = cv2.imread(
    "images/original.jpg",
    cv2.IMREAD_GRAYSCALE
)


# Check whether image was loaded
if image is None:

    print("Error: Image not found or path is incorrect.")

    exit()


print("Image loaded successfully")


# -----------------------------------
# 4. Get Secret Key
# -----------------------------------

print("\nEnter your secret key values:")

x0 = float(input("Enter x0 (between 0 and 1, e.g. 0.5): "))

r = float(input("Enter r (between 3.57 and 4, e.g. 3.99): "))


# -----------------------------------
# 5. Validate Key
# -----------------------------------

if not (0 < x0 < 1):

    print("x0 must be between 0 and 1")

    exit()


if not (3.57 < r <= 4):

    print("r must be between 3.57 and 4")

    exit()


# -----------------------------------
# 6. Encryption
# -----------------------------------

encrypted_image = encrypt_decrypt_image(
    image,
    x0,
    r
)


cv2.imwrite(
    "images/encrypted_image.png",
    encrypted_image
)

print("Image encrypted successfully!")

print("Encrypted image saved as:")
print("images/encrypted_image.png")


# -----------------------------------
# 7. Decryption
# -----------------------------------

decrypted_image = encrypt_decrypt_image(
    encrypted_image,
    x0,
    r
)


cv2.imwrite(
    "images/decrypted_image.png",
    decrypted_image
)

print("Image decrypted successfully!")

print("Decrypted image saved as:")
print("images/decrypted_image.png")


# -----------------------------------
# 8. Display Images
# -----------------------------------

plt.figure(figsize=(12, 4))


# Original
plt.subplot(1, 3, 1)

plt.title("Original Image")

plt.axis("off")

plt.imshow(image, cmap="gray")


# Encrypted
plt.subplot(1, 3, 2)

plt.title("Encrypted Image")

plt.axis("off")

plt.imshow(encrypted_image, cmap="gray")


# Decrypted
plt.subplot(1, 3, 3)

plt.title("Decrypted Image")

plt.axis("off")

plt.imshow(decrypted_image, cmap="gray")


plt.tight_layout()

plt.show()