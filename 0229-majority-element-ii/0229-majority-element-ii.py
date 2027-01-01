class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        count1, count2 = 0, 0
        el1, el2 = None, None
        res = []

        for num in nums:
            if (count1 == 0 and el2 != num):
                count1 = 1
                el1 = num

            elif (count2 == 0 and el1 != num):
                count2 = 1 
                el2 = num

            elif el1 == num:
                count1 += 1
            
            elif el2 == num:
                count2 += 1

            else:
                count1 -= 1
                count2 -= 1

        count1, count2 = 0, 0
        for num in nums:
            if el1 == num:
                count1 += 1
            if el2 == num:
                count2 += 1
        
        mini = len(nums) // 3 + 1
        if count1 >= mini: res.append(el1)
        if count2 >= mini: res.append(el2)

        res.sort()
        return res