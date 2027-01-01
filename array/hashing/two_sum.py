arr = list(map(int , input("Enter the value : ").split()))
target = int(input("Enter the value : "))
n = len(arr)

first_value = arr[0]

for i in range( 1 ,n):
    if first_value + arr[i] == target:
        print(first_value , arr[i])
        break
    
    

