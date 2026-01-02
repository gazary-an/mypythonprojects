def ceasar_encrypt(letter, step):
    letter1 = ''
    if letter.isupper():
        letter1 += chr(1040 + ((ord(letter) - 1040 + step) % 32))
    else:
        letter1 += chr(1072 + ((ord(i) - 1072 + step) % 32))
    return letter1

def ceasar_decrypt(letter, step):
    letter1 = ''
    if letter.isupper():
        letter1 += chr(1040 + ((ord(letter) - 1040 - step) % 32))
    else:
        letter1 += chr(1072 + ((ord(i) - 1072 - step) % 32))
    return letter1

s = input()
s_new = ''

for step in range(25):
    for i in s:
        if i.isalpha() == False:
            s_new += i
        else:
            s_new += ceasar_decrypt(i, step)   
    print(s_new)