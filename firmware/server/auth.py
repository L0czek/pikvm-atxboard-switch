import hashlib
import binascii

class TokenManager:
    def __init__(self, fname: str):
        with open(fname, "r") as file:
            self.tokens = [ i.strip() for i in file.readlines() ]

    def check(self, token):
        sha256 = hashlib.sha256()
        sha256.update(token.strip())
        digest = binascii.hexlify(sha256.digest()).decode()

        return digest in self.tokens
