import random
import string

def substitution_codebook():
    alphabet=string.ascii_lowercase

    temp=""
    random_alpha=""

    for i in range(len(alphabet)):
        while temp in random_alpha:
            temp=random.choice(alphabet)
        random_alpha+=temp

    encbook={}
    for i in range(len(alphabet)):
        encbook[alphabet[i]]=random_alpha[i]

    decbook={}

    for k in encbook:
        temp=encbook[k]
        decbook[temp]=k

    return encbook, decbook

def encrypt(msg1, encbook):
    temp=""
    for c in msg1:
        c=encbook[c]
        temp+=c

    return temp

def decrypt(msg2,decbook):
    temp=""
    for c in msg2:
        c=decbook[c]
        temp+=c

    return temp

if __name__=='__main__':
    print("평문: ",end=" ")
    plaintext=input()

    encbook, decbook=substitution_codebook()

    ciphertext=encrypt(plaintext,encbook)
    print("암호화: ",ciphertext)

    deciphertext=decrypt(ciphertext, decbook)
    print("복호화: ",deciphertext) 