from PIL import Image
import math

# Function to encode a message into the image
def encode_image(image, message):
    # Convert message to binary
    binary_message = ''.join(format(ord(i), '08b') for i in message)
    binary_message += '1111111111111110'  # Delimiter to mark end of the message
    
    # Get image size
    pixels = image.load()
    width, height = image.size
    
    # Start encoding the message
    index = 0
    for y in range(height):
        for x in range(width):
            if index < len(binary_message):
                r, g, b = pixels[x, y]
                # Modify the least significant bit of each color channel to store the message
                r = (r & 0xFE) | int(binary_message[index])  # Modify LSB of red channel
                index += 1
                g = (g & 0xFE) | int(binary_message[index])  # Modify LSB of green channel
                index += 1
                b = (b & 0xFE) | int(binary_message[index])  # Modify LSB of blue channel
                index += 1
                pixels[x, y] = (r, g, b)  # Store the modified pixel back in the image
            else:
                return image
    return image

# Function to decode a message from the image
def decode_image(image):
    pixels = image.load()
    width, height = image.size
    binary_message = ''
    
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            # Extract the least significant bit from each color channel
            binary_message += str(r & 1)
            binary_message += str(g & 1)
            binary_message += str(b & 1)
    
    # Group the binary message into chunks of 8 (1 byte per character)
    # Find the message delimiter '1111111111111110' to stop decoding
    message = ''
    for i in range(0, len(binary_message), 8):
        byte = binary_message[i:i+8]
        if byte == '11111111':  # End delimiter found
            break
        message += chr(int(byte, 2))
    
    return message

# Main function to run the steganography process
def main():
    while True:
        # Ask for user input to choose between encode or decode mode
        mode = input("Please enter mode (E)ncode or (D)ecode: ").strip().lower()
        
        if mode == 'e':
            try:
                image_path = input("Enter the image filename (with extension): ")
                image = Image.open(image_path)  # Open the image
            except FileNotFoundError:
                print("Image does not exist in folder.")
                continue
            
            phrase = input("Please enter phrase to encode: ")
            encoded_image = encode_image(image, phrase)
            encoded_image.save('encoded_image.png')  # Save the encoded image
            print("Encoding complete.")
        
        elif mode == 'd':
            try:
                image_path = input("Enter the encoded image filename (with extension): ")
                image = Image.open(image_path)  # Open the encoded image
            except FileNotFoundError:
                print("Image does not exist in folder.")
                continue
            
            decoded_message = decode_image(image)
            print(f"Found: {decoded_message}")
        
        else:
            print("Invalid mode. Please enter (E) or (D).")
            continue
        
        # Prompt to encode or decode again
        again = input("Do you want to encode or decode again? (Y/N): ").strip().lower()
        if again != 'y':
            break

# Run the main function
if __name__ == "__main__":
    main()
