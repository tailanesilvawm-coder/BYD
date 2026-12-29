import hashlib, struct, time

def dsha256(b):
    return hashlib.sha256(hashlib.sha256(b).digest()).digest()

pszTimestamp = b"29/Dec/2026 Tribute to the BYD car factory: future of electric mobility"
scriptSig = b"\x04\xff\xff\x00\x1d\x01\x04" + bytes([len(pszTimestamp)]) + pszTimestamp
tx = (
    struct.pack("<I", 1) + b"\x01" + b"\x00"*32 + b"\xff\xff\xff\xff" +
    bytes([len(scriptSig)]) + scriptSig + b"\xff\xff\xff\xff\x01" +
    struct.pack("<Q", 120 * 100000000) +
    b"\x43\x41\x04\x67\x8a\xfd\xb0\xfe\x55\x48\x27\x19\x67\xf1\xa6\x71\x30\xb7\x10\x5c\xd6\xa8\x28\xe0\x39\x09\xa6\x79\x62\xe0\xea\x1f\x61\xde\xb6\x49\xf6\xbc\x3f\x4c\xef\x38\xc4\xf3\x55\x04\xe5\x1e\xc1\x12\xde\x5c\x38\x4d\xf7\xba\x0b\x8d\x57\x8a\x4c\x70\x2b\x6b\xf1\x1d\x5f\xac" +
    struct.pack("<I", 0)
)
merkle_root = dsha256(tx)
nTime = int(time.time())
nBits = 0x1e0ffff0
target = (nBits & 0xffffff) * 2**(8 * ((nBits >> 24) - 3))

print(f"nTime: {nTime}")
print(f"Merkle Root: {merkle_root[::-1].hex()}")
print("Minerando Bloco Genese no celular (aguarde alguns segundos)...")

for nonce in range(0, 0xffffffff):
    header = struct.pack("<I32s32sIII", 1, b"\x00"*32, merkle_root, nTime, nBits, nonce)
    h = dsha256(header)[::-1]
    if int.from_bytes(h, "big") < target:
        print(f"SUCESSO! nNonce: {nonce}")
        print(f"Genesis Hash: {h.hex()}")
        break
