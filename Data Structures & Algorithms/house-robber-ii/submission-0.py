
class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]

        def rob_linear(arr):
            prev2 = 0
            prev1 = 0

            for num in arr:
                take = num + prev2
                not_take = prev1

                curr = max(take, not_take)

                prev2 = prev1
                prev1 = curr

            return prev1

        case1 = rob_linear(nums[:-1])
        case2 = rob_linear(nums[1:])

        return max(case1, case2)
