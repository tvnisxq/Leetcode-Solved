class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        prefix, suffix = 1, 1
        n = len(nums)
        maximum = nums[0]

        for i in range(n):
            if prefix == 0: prefix = 1 
            if suffix == 0: suffix = 1 

            prefix *= nums[i]
            suffix *= nums[n-i-1]

            maximum = max(maximum, max(prefix, suffix))
    
        return maximum