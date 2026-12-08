n = int(input())
nums = []
for i in range(n):
    nums.append(int(input()))
sorted_nums = sorted(nums)
print("unsorted list:", nums)
print("sorted list:", sorted_nums)