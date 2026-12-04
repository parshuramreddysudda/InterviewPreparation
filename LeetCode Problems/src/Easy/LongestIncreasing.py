from typing import List

class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:

        int
        pass


def test_longestMonotonicSubarray_3105():
    sol = Solution()

    def validate(nums, expected):
        result = sol.longestMonotonicSubarray(nums)
        assert result == expected, (
            f"Failed for nums={nums}. Expected {expected}, got {result}"
        )

    # 🔬 Core examples
    validate([1, 4, 3, 3, 2], 2)
    validate([3, 3, 3, 3], 1)
    validate([3, 2, 1], 3)

    # 🔬 Edge cases
    validate([1], 1)
    validate([1, 2], 2)
    validate([2, 1], 2)
    validate([1, 1], 1)
    validate([], 0)

    # 🔬 Tricky cases
    validate([1, 2, 3, 4, 5], 5)
    validate([5, 4, 3, 2, 1], 5)
    validate([1, 2, 2, 3, 4], 3)
    validate([5, 4, 4, 3, 2], 3)
    validate([1, 2, 3, 2, 1], 3)
    validate([1, 3, 2, 4, 5, 6], 4)
    validate([6, 5, 4, 3, 2, 1, 2], 6)

    # 🔬 Large input
    validate(list(range(1, 1001)), 1000)
    validate(list(range(1000, 0, -1)), 1000)

    print("✅ All test cases passed!")


if __name__ == "__main__":
    test_longestMonotonicSubarray_3105()