# class `Salt`
class wait salt `str` type (optional)

class was load env

## Class functions

### byte_salt()
*input: `None` <br>
output: `bytes`*
<hr>
Primary function that return bytes from `os.urandom` 

### readable_salt()
*Absolute need defined salt* <hr>
*input: `None` <br>
output: `hex`*
<hr>
Second functions that not work if salt is None, u need generate it by `byte_salt()` or define it in class manualy 
and you can load salt in env storage by function `load_salt()`

### store_salt()
*Absolute need defined salt* <hr>
*input: `None` <br>
output: `None` <br>
create: `.env`*
<hr>
function for one-time store salt int `.env` file, this function cant rewrite salt, but u can delete file manually

### load_salt()
*input: `None` <br>
output: `bytes`*
<hr>

load salt from `.env` file


# class `EncKey`