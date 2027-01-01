nums = list(map(int, input("Enter the value : ").split()))
n = len(nums)
hash_map = {}

for i in nums:
    if i in hash_map:
        hash_map[i] += 1
    else:
        hash_map[i] = 1

result = []
for key, value in hash_map.items():
    if value > n/3:
        result.append(key)

print(result)