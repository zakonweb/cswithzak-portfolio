# Saved from CS with ZAK · https://cswithzak.com/tools/pseudocode-runner

# binary search - Iterative Septre
import random as r
def bSearch(arr, target):
    lb = 0
    ub = len(arr) -1
    while lb <= ub:
        mid = (lb+ub)//2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lb = mid +1
        else:
            ub = mid -1
    return -1

x = sorted([r.randint(1,25) for _ in range(10)])
print(x)
SearchVal = int(input('Enter value to search: '))
RetVal = bSearch(x, SearchVal)
if RetVal == -1:
    print(SearchVal,'is not found!')
else:
    print(SearchVal,'is found at location:',RetVal)
