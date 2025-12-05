---
Title: "Steganography Program"
Submitted to: "Jonathan Lee"
Submitted by: "Younus Khan"
Date: "12-06-2025"
---

# Steganography Program in Python

## Overview

This program allows you to perform **Steganography** on an image. Steganography is the process of hiding a secret message within an image. The hidden message is embedded in the image's pixel data without causing noticeable changes to the image's appearance. The program lets you either **encode** a message into an image or **decode** the message from an image.

### Key Features:
- **Encode a message**: Embeds a secret message into an image by modifying the least significant bits (LSB) of the image's pixels.
- **Decode a message**: Extracts the hidden message from the image by reading the LSB of the pixels.
- **User Interaction**: The program prompts the user to choose between encoding or decoding, input a message, and handles errors gracefully if the image file doesn't exist.

## Requirements

Before running the program, ensure you have the following Python libraries installed:

- **Pillow**: Used for opening and manipulating images.
