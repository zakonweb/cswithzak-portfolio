# Saved from CS with ZAK · https://cswithzak.com/tools/python-runner

# *Bubble sort Python - Scepter*
DataArray = [60, 53, 18, 42, 19, 21]  # global array of 6 integers

def BubbleSort():
    # sorts DataArray and returns the number of passes made
    Passes = 0
    Boundary = 5          # one pass compares index 0 up to Boundary - 1 with its neighbour
    Swapped = True
    while Swapped == True and Boundary > 0:
        Swapped = False
        for Index in range(0, Boundary):
            if DataArray[Index] > DataArray[Index + 1]:   # use < for descending order
                Temp = DataArray[Index]
                DataArray[Index] = DataArray[Index + 1]
                DataArray[Index + 1] = Temp
                Swapped = True
        Boundary = Boundary - 1
        Passes = Passes + 1
    return Passes

# main program
PassesMade = BubbleSort()
for Index in range(0, 6):
    print(DataArray[Index])
print("Passes made: " + str(PassesMade))
