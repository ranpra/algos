arr=[9,1,4,3,8,6,2]
target =5

arr = sorted(arr)
l,r = 0,len(arr) -1

while l <r:
    s=arr[l]+arr[r]
    if s == target:
        print(arr[l],arr[r])
        l=l+1
        r=r-1
    elif s<target:
        l = l+1
    else:
        r=r-1

