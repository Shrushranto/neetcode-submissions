class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ansList = []
        curList = []

        def helper(i,nums,target,curList):

            if target == 0:
                ansList.append(curList.copy())
                return

            if target < 0 or i >= len(nums):
                return
                
            curList.append(nums[i])
            helper(i,nums,target-nums[i],curList)
            curList.pop()
            helper(i+1, nums,target,curList)


        helper(0, nums, target, curList)
        return ansList


        