from Crypto.PublicKey import RSA
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.Random import get_random_bytes
import os
import lib.tools as tools

def newkey():
    key = RSA.generate(2048)
    
    private_key = key.export_key()
    with open("private.pem", "wb") as file_out:
        file_out.write(private_key)
    file_out.close()

    public_key = key.publickey().export_key()
    with open("receiver.pem", "wb") as file_out:
        file_out.write(public_key)
    file_out.close()

def chiffre(data, path, key):
    Rsa_Pub_key = RSA.import_key(open(key).read())
    session_key = get_random_bytes(16)
    cipher_rsa = PKCS1_OAEP.new(Rsa_Pub_key)
    enc_session_key = cipher_rsa.encrypt(session_key)
    cipher_aes = AES.new(session_key, AES.MODE_EAX)
    ciphertext, tag = cipher_aes.encrypt_and_digest(data)
    with open(path, "wb") as out:
        [ out.write(x) for x in (enc_session_key, cipher_aes.nonce, tag, ciphertext) ]
    out.close()
    b = tools.binary.read(path)
    #os.remove(path)
    return(b)

def read(data, path,key):
    
    tools.binary.write(data, path)

    private_key = RSA.import_key(open(key).read())
    file_in = open(path, "rb")
    enc_session_key, nonce, tag, ciphertext = \
        [ file_in.read(x) for x in (private_key.size_in_bytes(), 16, 16, -1) ]
    file_in.close()
    cipher_rsa = PKCS1_OAEP.new(private_key)
    session_key = cipher_rsa.decrypt(enc_session_key)
    cipher_aes = AES.new(session_key, AES.MODE_EAX, nonce)
    data = cipher_aes.decrypt_and_verify(ciphertext, tag)
    os.remove(path)
    return(data.decode("utf-8"))

#print(chiffre("test","test.temp","receiver.pem"))
#print(read(cc, "test.temp", "private.pem"))