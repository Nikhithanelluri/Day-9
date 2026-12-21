def remove_even(l,i):
    if i == len(l):
        return []
    if l[i]%2 != 0:
        return remove_even(l,i+1)
    return [l[i]]+remove_even(l,i+1)
l=list(map(int,input().split(',')))
print(remove_even(l,0))
