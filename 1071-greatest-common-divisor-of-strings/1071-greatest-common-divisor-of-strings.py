class Solution(object):
    def gcdOfStrings(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str
        """
        len1 = len(str1)
        len2 = len(str2)

        def isDivisor(l):
            # First we wanna check if l is a factor of both the strings
            # If the candidate length doesn't divide both string lengths perfectly, reject it immediately. If this is False: return False doesnt execute
            if len1%l or len2%l: 
                return False

            # Storing the factors that tell us how many times do we have 
            # to multiply 'l' to get string1 and string2
            f1, f2 = len1 // l, len2 // l
            return str1[:l] * f1 == str1 and str1[:l] * f2 == str2

        '''
        Greedy Approach:
        starting from the end
        assuming that the longest common factor is the entire 
        smaller string, then decreasing len by 1 per iteration 
        0 means last index in reversed traversal: but last index is
        excluded which serves our purpose as we need atleast 1 char for 
        comparison        
        '''
        for l in range(min(len1, len2), 0, -1):
            if isDivisor(l):
                return str1[:l]

        return ""