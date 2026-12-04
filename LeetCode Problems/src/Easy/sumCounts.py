class Solution:
    def sumCounts(self, nums):
        # ❌ Implement your solution here

        for i in range(len(nums)):
            
        pass


def test_sumCounts_2913():
    sol = Solution()

    def validate(nums, expected):
        result = sol.sumCounts(nums)
        assert result == expected, (
            f"❌ Failed for nums={nums}. "
            f"Expected {expected}, got {result}"
        )

    # 🔬 Core examples
    validate([1,2,1], 15)
    validate([1,1], 3)
    validate([1,2,3], 14)

    # 🔬 Edge cases
    validate([1], 1)                         # Single element
    validate([5], 1)                         # Single element
    validate([1,1], 3)                       # All equal
    validate([1,2], 5)                       # All distinct
    validate([], 0)                          # Empty input

    # 🔬 Corner / tricky cases
    validate([1,2,1,2], 26)
    validate([1,2,3,1], 30)
    validate([1,1,1], 6)
    validate([1,2,2], 8)
    validate([2,1,2], 8)
    validate([1,2,3,2], 29)
    validate([1,2,3,4], 30)
    validate([4,3,2,1], 30)
    validate([1,2,1,3,2], 45)
    validate([1,1,2,2], 16)

    # 🔬 Repeated-pattern cases
    validate([1,2,1,2,1], 45)
    validate([1,2,3,1,2,3], 96)
    validate([1,1,1,1], 10)
    validate([1,2,2,2], 13)

    # 🔬 Large input cases
    validate(list(range(100)), 338350)
    validate([1] * 100, 5050)
    validate(list(range(1000)), 333833500)

    print("✅ All test cases passed!")


# Run tests
if __name__ == "__main__":
    test_sumCounts_2913()