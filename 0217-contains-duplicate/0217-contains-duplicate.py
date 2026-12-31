class Solution(object):
    def containsDuplicate(self, nums):
        res = []
        seen = set()
        for i in range(len(nums)):
            if nums[i] in seen:
                return True
            else:
                seen.add(nums[i])
        return False
