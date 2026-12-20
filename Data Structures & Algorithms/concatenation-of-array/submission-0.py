class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        newList = []

        for i in range (2 * len(nums)):
            j = i % len(nums)
            newList.append(nums[j])

        return newList
