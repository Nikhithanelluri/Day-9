def fun(l,i,t):
    if l[i]< t or i<0 :
        l.insert(i+1,t)
        return
    fun(l,i-1,t)
l=[2,5,7,9]
t=4
i=len(l)-1
fun(l,i,t)
print(l)
