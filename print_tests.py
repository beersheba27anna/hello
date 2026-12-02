from unittest_print import print_results, print_test
from functions import cipher_shift, decipher_shift


text = "Hello World!"
text_cipher_1 = 'Ifmmp!Xpsme"'
text_cipher_neg_1 = "Gdkkn~Vnqkc "
text_1000 = "H"
text_cipher_1000 = "z"

print_test(
    f"cipher by shift on 1 of {text}", text_cipher_1,\
    cipher_shift(text, 1))
print_test(
    f"cipher by shift on -1 of {text}", text_cipher_neg_1, \
    cipher_shift(text, -1))
print_test(
    f"cipher by shift on 1000 of {text_1000}", text_cipher_1000, \
    cipher_shift(text_1000, 1000))
print_test(
    f"decipher by shift 1 of {text_cipher_1} ", text,\
    decipher_shift(text_cipher_1,1))
print_test(
    f"decipher by shift on -1 of {text_cipher_neg_1}", text, \
    decipher_shift(text_cipher_neg_1, -1))


print_results()
