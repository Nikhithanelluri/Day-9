def fun(l,i):
    if i<0 :
        return
    x=l[i]
    fun(l,i-1,)
    l[len(l)-i-1]=x
    return
l=[2,5,7,9]
t=4
i=len(l)-1
fun(l,i)
print(l)
