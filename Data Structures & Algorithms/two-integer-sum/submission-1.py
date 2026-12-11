class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       dict_ans={}
       for i in range(len(nums)):
           diff = target-nums[i]
           if diff in dict_ans:
               return [dict_ans[diff] , i]
           dict_ans[nums[i]] = i
