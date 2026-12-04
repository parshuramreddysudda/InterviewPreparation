class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        # ❌ Implement your solution here

        dp = [0] * (n+1)
        dp[0] = costs[0]
        dp[1] = costs[1] + pow(1,2)
        dp[2] = min(costs[2] + pow(2,2),dp[1])

        for i in range(3,n):
            dp[i] = costs[i] + min()

        return dp[-2]


def test_climbStairs_3693():
    sol = Solution()

    def validate(n, costs, expected):
        result = sol.climbStairs(n, costs)
        assert result == expected, (
            f"❌ Failed for n={n}, costs={costs}. "
            f"Expected {expected}, got {result}"
        )

    # 🔬 Core examples
    validate(4, [1,2,3,4], 5)
    validate(4, [5,1,6,2], 11)
    validate(3, [1,2,3], 3)

    # 🔬 Edge cases
    validate(1, [5], 5)
    validate(2, [1,2], 2)
    validate(2, [10,1], 1)
    validate(3, [1,1,1], 1)

    # 🔬 Corner / tricky cases
    validate(4, [1,100,1,1], 2)
    validate(5, [1,100,100,100,1], 2)
    validate(5, [10,1,10,1,10], 2)
    validate(6, [1,2,3,4,5,6], 6)
    validate(6, [6,5,4,3,2,1], 6)
    validate(7, [100,1,100,1,100,1,100], 3)

    # 🔬 Repeated costs
    validate(10, [1,1,1,1,1,1,1,1,1,1], 4)
    validate(10, [5,5,5,5,5,5,5,5,5,5], 20)

    # 🔬 Large input cases
    validate(100, [1] * 100, 34)
    validate(1000, [1] * 1000, 334)

    print("✅ All test cases passed!")


# Run tests
if __name__ == "__main__":
    test_climbStairs_3693()