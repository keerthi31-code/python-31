# arr=[4,2,2,8,3,3]
def counting_sort(arr):
    maximum = max(arr)
    count = [0] * (maximum + 1)   #creating count array

    for num in arr:
        count[num] += 1   #count frequencies

    '''
    count[4]+=1
    [0,0,0,0,1,0,0,0,0]
    count[2]+=1
    [0,0,1,0,1,0,0,0,0]
    finally index:[0,1,2,3,4,5,6,,7,8]
            count:[0 1 2 2 1 0 0 0 1]
    '''

    # prefix sum
    for i in range(1, len(count)):
        count[i] += count[i-1]

    '''
    i=1
    count[1] =1+ (1-1)=0=1
    count[2]=2+1=3...so on
    1 at postiton 1
    2 at position 3..... 8 at position 7
    '''

    output = [0] * len(arr)

    for i in range(len(arr)-1, -1, -1):
        num = arr[i]
        output[count[num]-1] = num
        count[num] -= 1

    return output

arr = [4,2,2,8,3,3,1]
print(counting_sort(arr))


def counting_sort(arr):
    maximum = max(arr)
    count = [0] * (maximum + 1)   #creating count array

    for num in arr:
        count[num] += 1   #count frequencies
    for i in range(1, len(count)):
        count[i] += count[i-1]
    output = [0] * len(arr)

    for i in range(len(arr)-1, -1, -1):
        num = arr[i]
        output[count[num]-1] = num
        count[num] -= 1

    return output

arr = [8,4,3,5,5,8,2,1]
print(counting_sort(arr))



#Stable counting sort--------------
#a = [3, 3, 2, 4]

def count_sort(arr):

    max_val = max(arr)

    count = [0]*(max_val+1)#[0 0 0 0 0] = [0 0 1 2 1]

    #freq
    for num in arr:
        count[num]+=1

    #cumulative count

    for i in range(1, len(count)): #[0 0 1 3 4]
        count[i]+=count[i-1]

    output = [0]*len(arr)

    #right-left--

    for j in reversed(arr):
        output[count[j]-1] = j
        count[j]-=1

    return output


b= [3, 3, 2, 4]
a = [8,6,4,9,1,2]

print(count_sort(a))
print(count_sort(b)) 
print('chilukuru balaji temple')
print('keerthi')
print('nani')
print('choti')
print('aashritha')
print('manasa')
print('sriya')
print('narri')
print('pranay')
print('naniiiiii')