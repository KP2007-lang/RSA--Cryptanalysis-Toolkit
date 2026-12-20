
import struct

MAGIC = b"STEG"

message = "HELLO"

payload = message.encode("utf-8")

length_bytes = struct.pack(">I", len(payload))

data_to_hide = MAGIC + length_bytes + payload

print("Original message:", message)
print("Message length:", len(payload))
print("Magic signature:", MAGIC)
print("Length bytes:", length_bytes)
print("Complete hidden data:", data_to_hide)
print("Total bytes:", len(data_to_hide))
