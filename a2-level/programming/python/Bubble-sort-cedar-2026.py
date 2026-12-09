# Saved from CS with ZAK · https://cswithzak.com/tools/pseudocode-runner

# Bubble Sort - Python
def BubbleSort():
   Swapped = True
   Passes = 0
   Runs = 5
   while Runs > 0 and Swapped == True:
      Swapped = False
      for i in range(6):
         if DataArray[i] > DataArray[i +1]:
            Swapped = True
            DataArray[i], DataArray[i +1] = DataArray[i +1], DataArray[i]
      Runs -= 1
      Passes += 1
   print("Passes:", Passes)

DataArray = [6,0,3,9,7,15,2]
print("Unsorted Array:")
print(DataArray)
print()
BubbleSort()
print("Sorted Array:")
print(DataArray)
#End of Program
