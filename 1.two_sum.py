class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            j = i + 1
            while j < len(nums):
                if nums[i] + nums[j] == target:
                    return i,j
                else:
                    j += 1
                
obj = Solution()
print(obj.twoSum([1,2,4],6))
                
        