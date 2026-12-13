class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        result = [1] * n

        prefix = 1
        for i in range(n):
            result[i] = prefix
            if i < n-1:
                prefix *= nums[i]

        suffix = 1
        for i in range(n-1, -1, -1):
            result[i] *= suffix
            if i > 0:
                suffix *= nums[i]  


        return result
