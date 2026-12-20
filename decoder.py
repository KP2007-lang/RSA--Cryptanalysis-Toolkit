
from PIL import Image

def bits_to_bytes(bits):

    data = bytearray()

    for i in range(0, len(bits), 8):

        byte_bits = bits[i:i+8]

        value = 0

        for bit in byte_bits:

            value = (value << 1) | bit

        data.append(value)

    return bytes(data)


image = Image.open("encoded.png").convert("RGB")

width, height = image.size


bits = []

for y in range(height):

    for x in range(width):

        pixel = image.getpixel((x, y))

        for channel in pixel:

            bit = channel & 1

            bits.append(bit)


message_length_bits = 16

if len(bits) < message_length_bits:

    print("Error: Image does not contain enough data!")

else:

    # Take only the first 16 bits
    message_bits = bits[:message_length_bits]

    data = bits_to_bytes(message_bits)

    message = data.decode("utf-8")

    print("Hidden message:", message)
