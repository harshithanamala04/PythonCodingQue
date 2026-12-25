# Find the Missing Number
# A list contains distinct numbers from 1 through n, with one number missing. Find it.
# Example: [1, 2, 4, 5] → 3

nums = list(map(int,input("Enter Numbers:").split()))
n = len(nums) + 1

expected_sum = n * (n + 1) // 2
total_sum = sum(nums)

missing_num = expected_sum - total_sum
print(missing_num)

