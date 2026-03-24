import jwt
token= input("ENTER YOUR JWT TOKEN: ")
try:
    decoded_data = jwt.decode(token, options={"verify_signature": False})
    print("Decoded Token:", decoded_data)
except jwt.DecodeError:
    print("Invalid token! Unable to decode.")