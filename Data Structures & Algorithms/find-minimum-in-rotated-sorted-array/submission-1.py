class Solution:
    def findMin(self, nums: List[int]) -> int:
        # binary search on sorted rotated array

        l = 0
        r = len(nums)-1

        # remember plus LEFT offset to calculate middle index
        # if the midpoint is greater than the left,
        # that means it has been strictly increasing since the left.
        # The min can be at the leftmost element or it can be in the right.
        # Only way to check is by comparing it to right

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