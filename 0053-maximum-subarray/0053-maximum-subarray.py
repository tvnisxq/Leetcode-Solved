class Solution(object):
    def maxSubArray(self, nums):
        """
        Find the maximum sum of a contiguous subarray
        using Kadane's Algorithm.
        """

        # Stores the maximum subarray sum found so far.
        # Initialize with nums[0] to handle all-negative arrays.
        maxSub = nums[0]

        # Stores the sum of the current candidate subarray.
        currSum = 0

        # Traverse each element exactly once.
        for n in nums:

            # A negative running sum reduces the sum of any
            # future subarray. Discard it and start fresh.
            if currSum < 0:
                currSum = 0

            # Extend the current subarray with the current element.
            currSum += n

            # Update the best subarray sum encountered so far.
            maxSub = max(maxSub, currSum)

        return maxSub
