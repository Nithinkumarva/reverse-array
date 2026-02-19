from typing import List

def reverseArray(nums: List[int]) -> List[int]:
    # Your code here - modify in place
    pass

# Read input
nums = list(map(int, input().split()))
result = reverseArray(nums)
print(' '.join(map(str, result)))