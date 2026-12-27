from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        goalsMap = defaultdict(int)

        for i in range (len(nums)): 
            if nums[i] in set(goalsMap.keys()): 
                return [goalsMap[nums[i]], i]
           
            
            goal = target - nums[i]
            goalsMap[goal] = i



