import cv2
import matplotlib.pyplot as plt

def task1_image_grayscale(image_path):
    """
    Load an image, convert to grayscale, display both, and save grayscale image.
    """
    # Load image
    original_image = cv2.imread(image_path)
    if original_image is None:
        raise FileNotFoundError(f"Image not found at {image_path}")

    # Convert to grayscale
    gray_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)

    # Display original and grayscale
    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.imshow(cv2.cvtColor(original_image, cv2.COLOR_BGR2RGB))
    plt.title("Original Image")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.imshow(gray_image, cmap="gray")
    plt.title("Grayscale Image")
    plt.axis("off")

    plt.show()

    # Save grayscale image
    cv2.imwrite("photo_gray.jpg", gray_image)
    print("Grayscale image saved as photo_gray.jpg")

if __name__ == "__main__":
    task1_image_grayscale("../photo.jpeg")