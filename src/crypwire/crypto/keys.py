import hashlib

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives import serialization


def generate_keys() -> tuple[Ed25519PrivateKey, Ed25519PublicKey]:  # Function to generate fresh Private & Public Ed25519 Key Pair
    signing_key_private = Ed25519PrivateKey.generate() # Generate Ed25519 Private Key
    signing_key_public = signing_key_private.public_key() # Derive the Public Key from the Private
    return signing_key_private, signing_key_public # Return freshly generated Key Pair

def fingerprint_public(public_key : Ed25519PublicKey) -> str: # Function used for Key fingerprinting
    public_key_raw = public_key.public_bytes_raw()
    public_key_hash = hashlib.sha256(public_key_raw).hexdigest() # Convert the Key's hash into Hexadecimal format
    return public_key_hash

def store_keys():
    raise NotImplementedError

def load_keys():
    raise NotImplementedError