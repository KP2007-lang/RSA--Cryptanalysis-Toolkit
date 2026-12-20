
from PIL import Image


def bytes_to_bits(data):

    bits = []

    for byte in data:

        for position in range(7, -1, -1):

            bit = (byte >> position) & 1

            bits.append(bit)

    return bits


def set_lsb(value, bit):

    return (value & 0b11111110) | bit


image = Image.open("original.png").convert("RGB")

width, height = image.size


message = "KARTIKEYA PANDEY"

data = message.encode("utf-8")


bits = bytes_to_bits(data)

width , height = image.size

print(width, height)


capacity_bits = width * height * 3

if len(bits) > capacity_bits:

    print("Error: Message is too large!")

else:


    bit_index = 0

    for y in range(height):

        for x in range(width):

            pixel = list(image.getpixel((x, y)))

            for channel_index in range(3):

                if bit_index < len(bits):

                    pixel[channel_index] = set_lsb(
                        pixel[channel_index],
                        bits[bit_index]
                    )

                    bit_index += 1

            image.putpixel((x, y), tuple(pixel))

    

    image.save("encoded.png")

    print("Message hidden successfully!")
    print("Total bits embedded:", bit_index)