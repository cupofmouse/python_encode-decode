import random
import string

alphabet=string.ascii_lowercase
k_alphabet=""
temp=""
kkk=random.randint(1,26)

for i in range(len(alphabet)):
    k_alphabet+=alphabet[i-kkk]

encbook={}

for i in range(len(alphabet)):
    encbook[alphabet[i]]=k_alphabet[i]
encbook[' ']=' '

org_stc=input("input something>> ")

for i in org_stc:
    print(encbook[i],end="")


