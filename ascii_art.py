#!/usr/bin/env python3

import cv2
import numpy as np
import sys

symbols_list = ["#", "-", "*", ".", "+", "o"]
threshold_list = [0, 50, 100, 150, 200]


def print_out_ascii(array):
    print("\nASCII ART:\n")

    for row in array:
        for e in row:
            print(symbols_list[int(e) % len(symbols_list)], end="")
        print()


def img_to_ascii(image):
    height, width = image.shape

    print(f"Original image size: {width}x{height}")

    new_width = max(1, width // 20)
    new_height = max(1, height // 40)

    print(f"Resized image size: {new_width}x{new_height}")

    resized_image = cv2.resize(
        image,
        (new_width, new_height),
        interpolation=cv2.INTER_AREA
    )

    thresh_image = np.zeros(resized_image.shape)

    for i, threshold in enumerate(threshold_list):
        thresh_image[resized_image > threshold] = i

    return thresh_image


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 ascii_art.py <image_path>")
        sys.exit(1)

    image_path = sys.argv[1]

    print(f"Loading image: {image_path}")

    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    if image is None:
        print("\nERROR: Could not load image.")
        print("Possible reasons:")
        print("- File does not exist")
        print("- File is empty")
        print("- File is not a valid image")
        sys.exit(1)

    ascii_art = img_to_ascii(image)

    print(f"ASCII array shape: {ascii_art.shape}")

    print_out_ascii(ascii_art)


if __name__ == "__main__":
    main()