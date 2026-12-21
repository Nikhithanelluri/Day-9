def product(n,p):
    if n==0:
        return p
    return product(n//10,p*(n%10))
    
n=int(input())
p=1
x=product(n,p)
print(x)
