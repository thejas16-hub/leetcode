class Solution(object):
    def findErrorNums(self, nums):

        duplicate = -1
        missing = -1

        # First loop: Find duplicate
        for num in nums:

            index = abs(num) - 1

            if nums[index] < 0:
                duplicate = abs(num)

            else:
                nums[index] = -nums[index]

        # Second loop: Find missing
        for i in range(len(nums)):

            if nums[i] > 0:
                missing = i + 1

        return [duplicate, missing]