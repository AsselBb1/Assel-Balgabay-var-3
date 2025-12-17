nums = [1,1,2,2,3]
seen = set()
result = []
for num in nums:
    if num not in seen:
        seen.add(num)
        result.append(num)
nums = result
print(nums)