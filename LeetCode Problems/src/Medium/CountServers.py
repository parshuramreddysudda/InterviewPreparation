class Solution:
    def countServers(self, grid):

        rowSum = [0] * len(grid)
        colSum = [0] * len(grid[0])
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    rowSum[i] += 1
                    colSum[j] += 1

        ans = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1 and (rowSum[i] > 1 or colSum[j] > 1):
                    ans += 1
        return ans


def test_countServers_1267():
    sol = Solution()

    def validate(grid, expected):
        result = sol.countServers(grid)
        assert result == expected, (
            f"❌ Failed for grid={grid}. "
            f"Expected {expected}, got {result}"
        )

    # 🔬 Core examples
    validate([[1,0],[0,1]], 0)
    validate([[1,0],[1,1]], 3)
    validate([[1,1,0,0],[0,0,1,0],[0,0,1,0],[0,0,0,1]], 4)

    # 🔬 Edge cases
    validate([[1]], 0)
    validate([[0]], 0)
    validate([[1,0,0]], 0)
    validate([[1,1,1]], 3)
    validate([[1],[1],[1]], 3)
    validate([[1],[0],[0]], 0)

    # 🔬 Corner / tricky cases
    validate([[1,0],[0,0]], 0)
    validate([[0,1],[0,1]], 2)
    validate([[1,1],[1,1]], 4)
    validate([[1,0,1],[0,1,0]], 0)
    validate([[1,0,1],[1,0,0]], 2)
    validate([[1,1,0],[0,1,0],[0,0,1]], 3)
    validate([[1,0,0],[0,1,1],[0,0,1]], 3)

    # 🔬 Larger patterns
    validate([[1,1,1],[1,1,1],[1,1,1]], 9)
    validate([[1,0,0,0],[1,0,0,0],[1,0,0,0],[0,0,0,1]], 3)
    validate([[1,1,0,0],[0,0,0,0],[1,1,0,0],[0,0,0,1]], 5)

    # 🔬 Large input cases
    validate([[1] * 100], 100)
    validate([[1] for _ in range(100)], 100)
    validate([[1 if i == j else 0 for j in range(100)] for i in range(100)], 0)

    print("✅ All test cases passed!")


if __name__ == "__main__":
    test_countServers_1267()