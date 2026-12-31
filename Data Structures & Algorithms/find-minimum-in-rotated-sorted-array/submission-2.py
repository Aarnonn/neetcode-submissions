class Solution:
    def findMin(self, nums: List[int]) -> int:
        # binary search on sorted rotated array

        l = 0
        r = len(nums)-1

        while l != r:
            mid = (r-l) // 2 + l
            left = nums[l]
            right = nums[r]
            middle = nums[mid]

            if right < middle:
                l = mid + 1
            else:
                r = mid

        return nums[l]