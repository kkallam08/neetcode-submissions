class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sumPairs = defaultdict(int)
        #basically, each index in list will be the keys and the value will be the corresponding number
        #that it needs to sum to the target

        for i in range(len(nums)):
            if nums[i] in sumPairs.keys():
                return [sumPairs[nums[i]], i]
            sumPairs[target - nums[i]] = i  
        
    
