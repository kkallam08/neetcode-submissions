class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        
        newArray = []

        for i in range(len(nums) * 2): 
            newArray.append(nums[i%len(nums)])

        return newArray