class Solution:
    def minimumBuckets(self, hamsters: str) -> int:

        start = 0
        count = 0
        n = len(hamsters)

        while start < len(hamsters):
            if hamsters[start] == 'H':
                if start + 1 < n and  hamsters[start + 1] == '.':
                    count += 1
                elif start - 1 >= 0 and hamsters[start - 1] == '.':
                    count += 1
                else:
                    return -1
            start += 1
        return count


def test_minimumBuckets_2086():
    sol = Solution()

    def validate(hamsters, expected):
        result = sol.minimumBuckets(hamsters)
        assert result == expected, (
            f"Failed for hamsters={hamsters}. Expected {expected}, got {result}"
        )

    # 🔬 Core examples
    validate("H..H", 2)
    validate(".H.H.", 2)
    validate(".HHH.", -1)
    validate("H", -1)
    validate(".", 0)

    # 🔬 Edge cases
    validate("HH", -1)
    validate("H.", 1)
    validate(".H", 1)
    validate("..H..", 1)
    validate("...", 0)

    # 🔬 Tricky cases
    validate("H.H", 1)
    validate("H.H.H", 2)
    validate("H..H..H", 2)
    validate(".H..H.", 2)
    validate("H...H", 2)
    validate("HH.HH", -1)
    validate("H.HH.H", -1)

    # 🔬 Larger cases
    validate("H.." * 100, 100)
    validate(".H." * 100, 100)

    print("✅ All test cases passed!")


if __name__ == "__main__":
    test_minimumBuckets_2086()