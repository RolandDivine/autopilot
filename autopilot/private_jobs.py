"""Private jobs for a public repo: the request is encrypted to a key only Actions can open, and the
reply is encrypted with a one-time key inside the request. Public logs show only ciphertext."""
import base64
import json

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes, serialization as ser
from cryptography.hazmat.primitives.asymmetric import padding, rsa

OAEP = padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)


def new_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=3072).private_bytes(
        ser.Encoding.PEM, ser.PrivateFormat.PKCS8, ser.NoEncryption()).decode()


def public_of(pem):
    return ser.load_pem_private_key(pem.encode(), None).public_key().public_bytes(
        ser.Encoding.PEM, ser.PublicFormat.SubjectPublicKeyInfo).decode()


def seal(pub_pem, ops):
    """-> (job string for the workflow, key that opens the reply)"""
    k = Fernet.generate_key()
    head = base64.b64encode(ser.load_pem_public_key(pub_pem.encode()).encrypt(k, OAEP)).decode()
    return head + "." + Fernet(k).encrypt(json.dumps(ops).encode()).decode(), k


def open_job(pem, job):
    head, body = job.strip().split(".", 1)
    k = ser.load_pem_private_key(pem.encode(), None).decrypt(base64.b64decode(head), OAEP)
    return json.loads(Fernet(k).decrypt(body.encode())), k
