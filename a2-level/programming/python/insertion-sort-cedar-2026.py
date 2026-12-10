# Saved from CS with ZAK · https://cswithzak.com/tools/pseudocode-runner

# *insertion sort - python*
import random as r
def insertionSort(arr):
    for i in range(len(arr)):
        key = arr[i]
        j = i -1
        while (j >= 0) and (arr[j] > key):
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key # insertion of key at the right place
    return arr
x = [r.randint(1,50) for _ in range(10)]            
print('Unsorted:', x)
x = insertionSort(x)
print('Sorted:', x)
