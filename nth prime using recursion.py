def isprime(n,i):
    if n<2:
        return False
    if (i>n//2):
        return True
    if (n%i==0):
        return False
    return isprime(n,i+1)
def nthprime(n,num,count):
    if count == n:
        return num-1
    if isprime(num,2):
        count+=1
    return nthprime(n,num+1,count)
n=int(input())
print(nthprime(n,2,0))
