def move_0(arr):
    temp = []
    count = 0
    for i in arr:
        if i!=0:
            temp.append(i)
        else:
            count +=1
    result = temp + [0]*count 
    for i in range(0,len(arr)):
        arr[i] = result[i]
    return arr 

print(move_0([1,4,0,7,0,0,8,9]))
                