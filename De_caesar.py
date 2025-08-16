import string

alphabet=string.ascii_lowercase

org_stc=input("input secret code>> ")
kkk=0

for kkk in range(0,26):
    k_alphabet=""
    for i in range(len(alphabet)):
        k_alphabet+=alphabet[i-kkk]

    encbook={}

    for i in range(len(alphabet)):
        encbook[alphabet[i]]=k_alphabet[i]
    encbook[' ']=' '

    for i in org_stc:
        print(encbook[i],end="")

    print()