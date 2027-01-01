class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = 0
        m_element = -1

        for num in nums:
            if count == 0:
                m_element = num
                count  = 1
            
            elif m_element == num:
                count += 1

            else:
                count -= 1

        return m_element 