import random

prime_number=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]
p=prime_number[random.randint(0,len(prime_number)-1)]
q=prime_number[random.randint(0,len(prime_number)-1)]

while(True):
    if(p==q):
        q=prime_number[random.randint(0,len(prime_number)-1)]
    else:
        break

print("p: "+str(p))
print("q: "+str(q))
z=p*q
print("z: "+str(z))
a=(p-1)*(q-1)
print("a: "+str(a))

def swap(e,f):
    tmp=e
    e=f
    f=tmp

def gcd(a,b):
    tmp=0
    if (a<b):
        swap(a,b)
    while(b!=0):
        r=a%b
        a=b
        b=r
        
    return a

def extended_gcd(n,a):
    if a==0:
        return n, 1, 0
    else:
        gcd, s1, t1=extended_gcd(a, n%a)
        s=t1
        t=s1-(n//a)*t1
        return gcd, s, t

while(True):
    n=random.randint(0,100)
    if (gcd(n,a)==1):
        break

gcd_n_a, s, t=extended_gcd(n,a)
S=s%a

print("public: "+str(z),str(n))
print("secret: "+str(p),str(q),str(S))

message=int(input("please input your message: "))

def exp(message, n, z):
    result=1
    x=message%z
    while(n>0):
        if(n%2==1):
            result=(result*x)%z
        x=(x*x)%z
        n=n//2
    return result

def RSA(message, n, z):
    return exp(message, n ,z)
def de_RSA(code, S, z):
    return exp(code, S, z)

code=RSA(message, n ,z)
print(code)
decode=de_RSA(code, S, z)
print(decode)