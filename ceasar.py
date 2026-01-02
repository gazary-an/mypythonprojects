def ceasar(letter, step):
    letter1 = ''
    for i in letter:
        if letter.isupper():
            letter1 += chr(65 + ((ord(letter) - 65 + step) % 26))
        else:
            letter1 += chr(97 + ((ord(letter) - 97 + step) % 26))
    return letter1

def ceasar_decrypt(letter, step):
    letter1 = ''
    if letter.isupper():
        letter1 += chr(65 + ((ord(letter) - 65 - step) % 26))
    else:
        letter1 += chr(97 + ((ord(i) - 97 - step) % 26))
    return letter1

s = input()
s_new = ''

for step in range(26):
    s_new = ''
    for i in s:
        if i.isalpha() == False:
            s_new += i
        else:
            s_new += ceasar_decrypt(i, step)
    print(step, s_new)
    print()