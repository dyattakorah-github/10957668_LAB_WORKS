def task3_binary_thresholding(pixel_value=180, threshold=150):
    """
    Calculate binary thresholding for a given pixel and threshold.
    Returns new pixel value (0 or 255).
    """
    new_value = 255 if pixel_value >= threshold else 0
    print(f"Pixel value {pixel_value} with threshold {threshold} becomes {new_value}")
    return new_value

if __name__ == "__main__":
    task3_binary_thresholding()
