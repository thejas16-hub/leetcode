class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        res = []
        for i in range(len(nums)):
            count =0
            fixed = nums[i]
            for j in range(len(nums)):
                if nums[j] < fixed:
                    count += 1
            res.append(count)
        return res