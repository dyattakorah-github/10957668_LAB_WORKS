import cv2
import matplotlib.pyplot as plt

def task2_color_space_histogram(image_path):
    """
    Load image, convert to different color spaces, display them, save conversions,
    and plot grayscale histogram.
    """
    # Load image
    original_image = cv2.imread(image_path)
    if original_image is None:
        raise FileNotFoundError(f"Image not found at {image_path}")

    # Convert to color spaces
    gray_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
    hsv_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2HSV)
    lab_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2LAB)

    # Display images
    plt.figure(figsize=(15, 10))

    plt.subplot(2, 2, 1)
    plt.imshow(cv2.cvtColor(original_image, cv2.COLOR_BGR2RGB))
    plt.title("Original Image")
    plt.axis("off")

    plt.subplot(2, 2, 2)
    plt.imshow(gray_image, cmap="gray")
    plt.title("Grayscale Image")
    plt.axis("off")

    plt.subplot(2, 2, 3)
    plt.imshow(cv2.cvtColor(hsv_image, cv2.COLOR_HSV2RGB))
    plt.title("HSV Image")
    plt.axis("off")

    plt.subplot(2, 2, 4)
    plt.imshow(cv2.cvtColor(lab_image, cv2.COLOR_LAB2RGB))
    plt.title("LAB Image")
    plt.axis("off")

    plt.show()

    # Save converted images
    cv2.imwrite("photo_gray.jpg", gray_image)
    cv2.imwrite("photo_hsv.jpg", hsv_image)
    cv2.imwrite("photo_lab.jpg", lab_image)
    print("Saved images: photo_gray.jpg, photo_hsv.jpg, photo_lab.jpg")

    # Plot histogram of grayscale image
    plt.figure(figsize=(8, 6))
    plt.hist(gray_image.ravel(), bins=256, range=[0, 256])
    plt.title("Grayscale Image Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")
    plt.show()

if __name__ == "__main__":
    task2_color_space_histogram("../photo.jpeg")