def fabonacci(n,a,b,s):
    if n==0:
        return s
    s=s+a
    return fabonacci(n-1,b,a+b,s)
n=int(input())
print( fabonacci(n,0,1,0))
