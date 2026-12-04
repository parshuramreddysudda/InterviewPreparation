class Solution:
    def digitSum(self, s: str, k: int) -> str:

        ans = s

        while len(ans) > k:
            temp = ans
            ans = ""
            for i in range(0,len(temp),k):
                ans += str(sum(map(int,temp[i:i+k])))


        return ans


def test_digitSum_2243():
    sol = Solution()

    def validate(s, k, expected):
        result = sol.digitSum(s, k)
        assert result == expected, (
            f"Failed for s={s}, k={k}. Expected {expected}, got {result}"
        )

    # 🔬 Core examples
    validate("11111222223", 3, "135")
    validate("00000000", 3, "000")
    validate("1234", 2, "37")

    # 🔬 Edge cases
    validate("1", 1, "1")
    validate("123", 3, "6")
    validate("123", 5, "123")
    validate("0", 1, "0")

    # 🔬 Tricky cases
    validate("99999", 2, "117")
    validate("123456789", 3, "45")
    validate("111111111", 2, "18")
    validate("987654321", 1, "987654321")
    validate("100000000", 2, "1")

    # 🔬 Larger cases
    validate("1234567890" * 10, 10, "450")
    validate("9" * 100, 10, "180")

    print("✅ All test cases passed!")


if __name__ == "__main__":
    test_digitSum_2243()