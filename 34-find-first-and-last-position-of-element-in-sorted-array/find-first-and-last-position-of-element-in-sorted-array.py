class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        n = len(nums)

        def lowerBound(nums, target):
            lb = -1
            low, high = 0, n - 1
            while low <= high:
                mid = (low + high) // 2
                if nums[mid] >= target:
                    lb = mid
                    high = mid - 1
                else:
                    low = mid + 1
            return lb

        def upperBound(nums, target):
            ub = n
            low, high = 0, n - 1
            while low <= high:
                mid = (low + high) // 2
                if nums[mid] > target:
                    ub = mid
                    high = mid - 1
                else:
                    low = mid + 1
            return ub

        lb = lowerBound(nums, target)
        if lb == -1 or nums[lb] != target:
            return [-1, -1]

        ub = upperBound(nums, target)
        return [lb, ub - 1]
        #TC-O(logN)
        #SC-O(1)
                

        