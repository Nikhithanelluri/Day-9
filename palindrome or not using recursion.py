def palindrome(n,rev,t):
    if n==0:
        if rev == t:
            return True
        else:
            return False
    return palindrome(n//10,rev*10+(n%10),t)
    
n=int(input())
rev=0
y=palindrome(n,rev,n)
print(y)
