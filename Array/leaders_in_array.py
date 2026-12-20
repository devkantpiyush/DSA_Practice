def leader(num):
    arr = []
    for i in range(len(num)-1):
        j = i+1
        flag = True
        while j<(len(num)-1):
            if num[i]>num[j]:
                j +=1
            else:
                flag = False  
                break 
        if flag==True:
            arr.append(num[i])
    arr.append(num[-1])
    return num        
#OPTIMAL APPROACH

def leader(num):
    arr = []
    max_right = num[-1]

    arr.append(max_right)

    for i in range(len(num)-2, -1, -1):
        if num[i] > max_right:
            arr.append(num[i])
            max_right = num[i]

    return arr[::-1]   

    