arr = list(map(int , input("Enter the value : ").split()))
n = len(arr)

hash_map = {}

for i in arr:
    if i in hash_map:
        hash_map[i] +=1
    else:
        hash_map[i] = 1

for key , value in hash_map.items():
    if value > n/2:
        print(key)
else:
    print("No value is more than n/2")        
        
                        