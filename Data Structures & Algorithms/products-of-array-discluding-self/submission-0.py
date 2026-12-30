class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        multi =1
        zero_counts = 0

        for num in nums:
            if num == 0:
                zero_counts+=1
            else:
                multi*=num
        
        for num in nums:
            if zero_counts >=2:
                    result.append(0)
                
            elif num == 0:
                    result.append(multi)
            else:
                if zero_counts > 0:
                    result.append(0)

                else:
                    result.append(int(multi/num))
        return result