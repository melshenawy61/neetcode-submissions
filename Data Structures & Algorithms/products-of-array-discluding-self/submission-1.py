import math

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_count = nums.count(0)
        if zero_count == 0:
            total_mul = math.prod(nums)
            return [ total_mul // n for n in nums]
        if zero_count == 1:
            total_mul_without_0 = 1
            for n in nums:
                if n == 0:
                    continue
                total_mul_without_0 *= n
            return [ 0 if n != 0 else total_mul_without_0 for n in nums]
        if zero_count > 1:
            return [0] * len(nums)
            