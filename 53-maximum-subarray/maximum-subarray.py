class Solution(object):
    def maxSubArray(self, nums):
        n = len(nums)
        maxi = float("-inf") #solving using kadane's algorithm
        total = 0

        for i in range(0, n):
            total = total + nums[i] # taking max value.if maxi>total increment total and if total>maxi make maxi=total
            maxi = max(maxi, total)

            if total < 0:
                total = 0 #kadane says if sum is negative make it 0 and then iterate next

        return maxi
        