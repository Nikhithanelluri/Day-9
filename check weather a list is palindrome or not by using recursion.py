def ispalindrome(l,i,j):
    if i>=j:
        return True
    if l[i]!=l[j]:
        return False
    return ispalindrome(l,i+1,j-1)
    
l=list(map(int,input().split()))
rev=0
y=ispalindrome(l,0,len(l)-1)
print(y)
