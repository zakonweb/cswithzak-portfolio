# Saved from CS with ZAK · https://cswithzak.com/tools/python-runner

# Binary search - Iterative
import random as r
def BSearch(arr, target):
    lb = 0
    ub = len(arr) -1
    while lb <= ub:
        mid = (lb + ub ) // 2
        if arr[mid] == target:
            return mid
        elif target > arr[mid]:
            lb = mid +1
        else:
            ub = mid -1
    return -1

x = sorted([r.randint(1,25) for _ in range (10)])
print(x)
SearchVal = int(input("Enter value to search: "))
RetVal = BSearch(x, SearchVal)
if RetVal == -1:
    print(SearchVal,'is not found.')
else:
    print(SearchVal,'is fount at location:',RetVal)
# end of the program
