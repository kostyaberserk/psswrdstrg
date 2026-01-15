from kdf import Salt

f = Salt()
bysalt = f.byte_salt()
resalt = f.readable_salt()
f.store_salt()

loaded = f.load_salt()

print(loaded)