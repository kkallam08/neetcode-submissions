class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sumPairs = defaultdict(int)
        #the corresponding number for the sum will be the key, and the value the index

        for i in range(len(nums)):
            if nums[i] in sumPairs.keys():
                return [sumPairs[nums[i]], i]
            sumPairs[target - nums[i]] = i  #pair is (corresponding value, index)
        
    
