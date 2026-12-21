def armstrong(n,s,p,t):
    if n==0:
        if s==t:
            return True
        else :
            return False
    return armstrong(n//10,s+(n%10)**p,p,t)
n=int(input())
s=0
p=len(str(n))
x=armstrong(n,s,p,n)
print(x)
