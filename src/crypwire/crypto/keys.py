import hashlib

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives import serialization


def generate_keys(): # Function to generate fresh Private & Public Keys

    signing_key_private = Ed25519PrivateKey.generate() # Generate Ed25519 Private Key
    signing_key_public = signing_key_private.public_key() # Derive the Public Key from the Private

    signing_key_public_bytes = signing_key_public.public_bytes_raw() # Str -> Bytes
    public_hash = hashlib.sha256(signing_key_public_bytes).hexdigest()

def store_keys():
    raise NotImplementedError

def load_keys():
    raise NotImplementedError