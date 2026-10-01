"""
LeetCode / NeetCode: Valid Parentheses
Difficulty: Easy
Link: https://neetcode.io/problems/validate-parentheses

Description:
Given a string s containing just the characters '(', ')', '{', '}', '[' and ']',
determine if the input string is valid.

An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.
"""


# ==============================================================================
# Solution (Reverse Stack with List Pop)
# Time Complexity:  O(N) - String traversed via pop operations
# Space Complexity: O(N) - Auxiliary list copy and stack storage
# ==============================================================================
class Solution:
    def isValid(self, s: str) -> bool:
        s_list = list(s)
        counters = [""]
        counter_brackets = {
            "(": ")",
            "[": "]",
            "{": "}",
        }

        while len(s_list) != 0:
            popped = s_list.pop()

            if popped not in counter_brackets.keys():
                counters.append(popped)
                continue

            if counters[-1] == counter_brackets[popped]:
                counters.pop()
            else:
                return False

        if len(counters) > 1:
            return False
        else:
            return True


# ==============================================================================
# Driver & Edge-Case Tests
# ==============================================================================
if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        {"name": "Case 1: Standard Simple Pair", "s": "()", "expected": True},
        {
            "name": "Case 2: Multiple Consecutive Valid Pairs",
            "s": "()[]{}",
            "expected": True,
        },
        {"name": "Case 3: Mismatched Bracket Types", "s": "(]", "expected": False},
        {"name": "Case 4: Nested Valid Pairs", "s": "([{}])", "expected": True},
        {
            "name": "Case 5: Interleaved / Improperly Nested",
            "s": "([)]",
            "expected": False,
        },
        {"name": "Case 6: Only Open Bracket", "s": "(", "expected": False},
        {"name": "Case 7: Only Close Bracket", "s": "]", "expected": False},
        {"name": "Case 8: Empty String", "s": "", "expected": True},
    ]

    print("=" * 70)
    print("Testing Valid Parentheses")
    print("=" * 70)

    for case in test_cases:
        actual = solution.isValid(case["s"])
        status = "PASS" if actual == case["expected"] else "FAIL"

        print(f"\n[{case['name']}]")
        print(f"  Input   : {case['s']}")
        print(f"  Expected: {case['expected']}")
        print(f"  Actual  : {actual} -> {status}")

    print("\n" + "=" * 70)
