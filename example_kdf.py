
# Example work with salt
from kdf import Salt

salt_manager = Salt()

salt_manager.byte_salt() # return random salt

salt_manager.store_salt() # store salt in .env file


# native load salt & define it in class

salt = salt_manager.load_salt()
salt2 = Salt(salt)


# return readable salt

readable_salt = salt2.readable_salt()
print(readable_salt)