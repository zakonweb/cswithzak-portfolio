# Saved from CS with ZAK · https://cswithzak.com/tools/python-runner

# binary search - iterative
import random
def binSearch(arr, target):
    lb = 0
    ub = len(arr) -1
    while lb <= ub:
        mid = (lb + ub) // 2
        print('ub:',ub,'\tlb:',lb,'\tmid:',mid)
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lb = mid + 1
        else:
            ub = mid - 1
    return -1

x = sorted([random.randint(1,100) for _ in range(15)])
print(x)
SearchVal = int(input('Enter valur to search: '))
i = binSearch(x, SearchVal)
if i == -1:
    print(SearchVal,'is not found in list')
else:
    print(SearchVal,'is found @',i)
