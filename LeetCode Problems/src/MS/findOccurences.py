class Solution:
    def findOcurrences(self, text, first, second):
        # ❌ Implement your solution here

        words = text.split()

        ans = []
        for i in range(len(words)-2):
            if words[i] == first and words[i+1] == second:
                ans.append(words[i+2])


        return ans


def test_findOcurrences_1078():
    sol = Solution()

    def validate(text, first, second, expected):
        result = sol.findOcurrences(text, first, second)
        assert result == expected, (
            f"❌ Failed for text={text!r}, first={first!r}, "
            f"second={second!r}. Expected {expected}, got {result}"
        )

    # 🔬 Core examples
    validate(
        "alice is a good girl she is a good student",
        "a", "good",
        ["girl", "student"]
    )
    validate(
        "we will we will rock you",
        "we", "will",
        ["we", "rock"]
    )

    # 🔬 Edge cases
    validate("a b c", "a", "b", ["c"])
    validate("a b", "a", "b", [])
    validate("a a a", "a", "a", ["a"])
    validate("a b a b c", "a", "b", ["a", "c"])

    # 🔬 Corner / tricky cases
    validate(
        "the quick brown fox jumps over the quick brown dog",
        "quick", "brown",
        ["fox", "dog"]
    )
    validate(
        "one two one two one two",
        "one", "two",
        ["one", "one"]
    )
    validate(
        "one two three two three four",
        "two", "three",
        ["four"]
    )
    validate(
        "a b c a b c a b d",
        "a", "b",
        ["c", "c", "d"]
    )
    validate(
        "hello hello hello hello",
        "hello", "hello",
        ["hello", "hello"]
    )

    # 🔬 No matching bigram
    validate("a b c d", "x", "y", [])
    validate("a a b a c", "a", "b", [])
    validate("the cat sat", "cat", "the", [])

    # 🔬 Large input cases
    text = " ".join(["a", "b", "c"] * 100)
    validate(text, "a", "b", ["c"] * 100)

    text = " ".join(["hello", "world"] * 100)
    validate(text, "hello", "world", ["hello"] * 100)

    print("✅ All test cases passed!")


if __name__ == "__main__":
    test_findOcurrences_1078()