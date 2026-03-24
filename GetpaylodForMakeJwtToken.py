 
def create_varint_field(field_number, value):
    field_header = (field_number << 3) | 0  # Varint wire type is 0
    return encode_varint(field_header) + encode_varint(value)

def create_length_delimited_field(field_number, value):
    field_header = (field_number << 3) | 2  # Length-delimited wire type is 2
    encoded_value = value.encode() if isinstance(value, str) else value
    return encode_varint(field_header) + encode_varint(len(encoded_value)) + encoded_value

def create_protobuf_packet(fields):
    packet = bytearray()
    
    for field, value in fields.items():
        if isinstance(value, dict):
            nested_packet = create_protobuf_packet(value)
            packet.extend(create_length_delimited_field(int(field), nested_packet))
        elif isinstance(value, int):
            packet.extend(create_varint_field(int(field), value))
        elif isinstance(value, str) or isinstance(value, bytes):
            packet.extend(create_length_delimited_field(int(field), value))
    
    return packet

def encode_varint(number):
    if number < 0:
        raise ValueError("Number must be non-negative")

    encoded_bytes = []
    while True:
        byte = number & 0x7F
        number >>= 7
        if number:
            byte |= 0x80
        encoded_bytes.append(byte)
        if not number:
            break

    return bytes(encoded_bytes)

# البيانات المراد ترميزها إلى بروتوباف
data = {
    "3": "2025-03-06 06:24:15",
    "4": "free fire",
    "5": 1,
    "7": "1.109.5",
    "8": "Android OS 9 / API-28 (PI/rel.cjw.20220518.114133)",
    "9": "Handheld",
    "10": "AT&T Mobility",
    "11": "WIFI",
    "12": 1280,
    "13": 720,
    "14": "240",
    "15": "x86-64 SSE3 SSE4.1 SSE4.2 AVX AVX2 | 2400 | 4",
    "16": 3942,
    "17": "Adreno (TM) 640",
    "18": "OpenGL ES 3.0",
    "19": "Google|1b83ec56-665f-40d9-a467-0679d8b7b0b1",
    "20": "74.208.197.20",
    "21": "en",
    "22": "c209bfe742c0e2a3ca39ef113f3fca40",
    "23": "4",
    "24": "Handheld",
    "25": "Asus ASUS_I005DA",
    "29": "cd00c3164f73a99579d0b8602d92e17cd758c82b0be5290897ed4f8f1a56e397",
    "30": 1,
    "41": "AT&T Mobility",
    "42": "WIFI",
    "57": "1ac4b80ecf0478a44203bf8fac6120f5",
    "60": 34338,
    "61": 30653,
    "62": 2479,
    "63": 914,
    "64": 32105,
    "65": 34338,
    "66": 32105,
    "67": 34338,
    "70": 4,
    "73": 1,
    "74": "/data/app/com.dts.freefireth-JwUSVfwREBQBwElpEpM4Ug==/lib/arm",
    "76": 1,
    "77": "5b892aaabd688e571f688053118a162b|/data/app/com.dts.freefireth-JwUSVfwREBQBwElpEpM4Ug==/base.apk",
    "78": 6,
    "79": 1,
    "81": "32",
    "83": "2019118105",
    "85": 3,
    "86": "OpenGLES2",
    "87": 255,
    "88": 4,
    "89": "E\u0001G\u0013\u0005TY\u0001E\u0004]\u0010\t\u0004LYE9[\u0004U\u0004\rl\\QW`\u0002\u000eo\u0001\u000f0",
    "92": 22886,
    "93": "3rd_party",
    "94": "KqsHTzB2uLLSQfzq1tSbf9VPI0uUFkh6sYkUmw5QjxRb09j5f6D6nawFo6rIfj0+WsorZ2eZW7Ua8DKUoTcubhbCVQQ=",
    "95": 111207,
    "97": 1,
    "98": 1,
    "99": "4",
    "100": "4"
}

# إنشاء حزمة بروتوباف
protobuf_packet = create_protobuf_packet(data)

# طباعة البيانات المرمزة بصيغة بروتوباف
print(protobuf_packet.hex())  # طباعة كهيكس