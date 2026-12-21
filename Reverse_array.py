a=[10,20,30,40]
i=0
j=len(a)-1
while i<j:
    a[i]=a[i]+a[j]
    a[j]=a[i]-a[j]
    a[i]=a[i]-a[j]
    i+=1
    j-=1
    print(a) # It will take 2 iteratons to reverse the array ,first iteration will swap 10 and 40 and second iteration will swap 20 and 30
print(a)