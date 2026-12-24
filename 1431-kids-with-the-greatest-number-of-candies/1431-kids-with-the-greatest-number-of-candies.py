class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        maxCandies = max(candies)
        # current candies + the extra candies must be more than or equal to
        # maxCandies
        return [(currNum + extraCandies >= maxCandies) for currNum in candies]