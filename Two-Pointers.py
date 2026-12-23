# Two sum of a Numbers , Target is 161 , for Sorted Arrray
a=[10,20,30,40,50,61,100,200,300]
target=161
i=0
j=len(a)-1
while(i<j):
    cur=a[i]+a[j]
    if cur==target:
        print(a[i],a[j])
        break
    elif cur>target:
        j=j-1
    elif cur<target:
        i=i+1