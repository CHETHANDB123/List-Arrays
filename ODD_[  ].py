a=[1,2,3,4,5]
i=0
j=len(a)-1
while i<j:
    i+=1
    j-=1
    print(a[i],a[j])
    print("-----")
    print(i,j)
if i==j:
    print("Array is ODD")
else:
    print("Array is EVEN")