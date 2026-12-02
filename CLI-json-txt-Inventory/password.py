import os
import time
import hashlib
import maskpass
import base64


# GENERAL PASSWORD ACCESS FOR BASIC APPLICATION


def run_password():
    encoded_password = base64.b64decode("emRtbg==").decode("utf-8")
    byte_password = bytes(encoded_password, 'utf-8')
    password = hashlib.sha256(byte_password, usedforsecurity=True).hexdigest()

    accept = maskpass.askpass(prompt="\n\n\t\tPASSWORD : ", mask="*").strip().lower()
    hashed_accept = hashlib.sha256(bytes(accept.encode())).hexdigest()
    if hashed_accept == password:
        print("\n\n\t\tWELCOME")
        os.system("cls")

    else:
        print("\n\n\t\tINCORRECT. TERMINATING.")
        time.sleep(2)
        os.system('taskkill /F /FI "WindowTitle eq Wii Lookup" /T')
