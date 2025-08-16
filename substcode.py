import random
import string
 
alphabet=string.ascii_lowercase
s_alphabet=""
temp="" 
org_stc=input("input secret code>> ")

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