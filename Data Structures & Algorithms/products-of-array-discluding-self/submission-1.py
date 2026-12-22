class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        arr  = [1] * n

        left = 1

        for i in range(n):
            arr[i] = left
            left *= nums[i]


        right = 1

        for j in range(n - 1, -1, -1):
            arr[j] *= right
            right *= nums[j]

        return arr



        