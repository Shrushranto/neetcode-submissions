class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        br = -1
        n = len(nums)
        
        for i in range(n-2, -1,-1):
            if nums[i] < nums[i+1]:
                br = i
                break
        
        if br == -1:
            nums.reverse()
            return
        
        for j in range(n-1,br,-1):
            if nums[j] > nums[br]:
                temp = nums[j]
                nums[j] = nums[br]
                nums[br] = temp
                break
        
        l=br+1
        r=n-1
        while l<r:
            t = nums[l]
            nums[l] = nums[r]
            nums[r] = t
            l+=1
            r-=1
