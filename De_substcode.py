import random
import string

alphabet=string.ascii_lowercase

org_stc=input("input secret code>> ")
i=0

for i in range(0,100):
    temp=""
    s_alphabet=""

    for i in range(len(alphabet)):
        while temp in s_alphabet:
            temp=random.choice(alphabet)
        s_alphabet+=temp

    encbook={}

    for i in range(len(alphabet)):
        encbook[alphabet[i]]=s_alphabet[i]
    encbook[' ']=' '

    for a in org_stc:
        print(encbook[a],end="")

    print(end="  ")