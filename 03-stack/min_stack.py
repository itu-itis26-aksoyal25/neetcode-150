"""
LeetCode / NeetCode: Min Stack
Difficulty: Medium
Link: https://neetcode.io/problems/minimum-stack

Summary:
Design a stack data structure that supports push, pop, top, and
retrieving the minimum element, all in O(1) time complexity.
"""


# ==============================================================================
# Solution (Two Stacks / Auxiliary Minimum Stack)
# Time Complexity:  O(1) - All operations (push, pop, top, getMin)
# Space Complexity: O(N) - Main stack and auxiliary minimums stack
# ==============================================================================
class MinStack:
    def __init__(self):
        self.st = []
        self.minimums = []

    def push(self, val: int) -> None:
        self.st.append(val)
        if len(self.minimums) == 0:
            self.minimums.append(val)
            return
        if self.minimums[-1] >= val:
            self.minimums.append(val)

    def pop(self) -> None:
        popped = self.st.pop()
        if popped == self.minimums[-1]:
            self.minimums.pop()

    def top(self) -> int:
        return self.st[-1]

    def getMin(self) -> int:
        return self.minimums[-1]


# ==============================================================================
# Driver & Edge-Case Tests
# ==============================================================================
if __name__ == "__main__":
    test_cases = [
        {
            "name": "Case 1: Standard Example",
            "ops": ["push", "push", "push", "getMin", "pop", "top", "getMin"],
            "vals": [1, 2, 0, None, None, None, None],
            "expected": [None, None, None, 0, None, 2, 1],
        },
        {
            "name": "Case 2: Duplicate Minimum Values",
            "ops": ["push", "push", "push", "pop", "getMin", "pop", "getMin"],
            "vals": [2, 0, 0, None, None, None, None],
            "expected": [None, None, None, None, 0, None, 2],
        },
        {
            "name": "Case 3: Negative Numbers",
            "ops": ["push", "push", "push", "getMin", "pop", "getMin"],
            "vals": [-2, 0, -3, None, None, None],
            "expected": [None, None, None, -3, None, -2],
        },
        {
            "name": "Case 4: Duplicate Min with Larger Value Between",
            "ops": [
                "push",
                "push",
                "push",
                "pop",
                "getMin",
                "pop",
                "getMin",
                "pop",
                "getMin",
            ],
            "vals": [2, 0, 4, None, None, None, None, None, None],
            "expected": [None, None, None, None, 0, None, 0, None, 2],
        },
        {
            "name": "Case 5: Strictly Increasing Sequence",
            "ops": ["push", "push", "push", "getMin", "pop", "getMin"],
            "vals": [1, 2, 3, None, None, None],
            "expected": [None, None, None, 1, None, 1],
        },
        {
            "name": "Case 6: Strictly Decreasing Sequence",
            "ops": ["push", "push", "push", "getMin", "pop", "getMin", "pop", "getMin"],
            "vals": [3, 2, 1, None, None, None, None, None],
            "expected": [None, None, None, 1, None, 2, None, 3],
        },
        {
            "name": "Case 7: Single Element",
            "ops": ["push", "top", "getMin"],
            "vals": [42, None, None],
            "expected": [None, 42, 42],
        },
    ]

    print("=" * 70)
    print("Testing Min Stack")
    print("=" * 70)

    for case in test_cases:
        min_stack = MinStack()
        actual = []

        for op, val in zip(case["ops"], case["vals"]):
            if op == "push":
                actual.append(min_stack.push(val))
            elif op == "pop":
                actual.append(min_stack.pop())
            elif op == "top":
                actual.append(min_stack.top())
            elif op == "getMin":
                actual.append(min_stack.getMin())

        status = "PASS" if actual == case["expected"] else "FAIL"

        print(f"\n[{case['name']}]")
        print(f"  Ops     : {case['ops']}")
        print(f"  Vals    : {case['vals']}")
        print(f"  Expected: {case['expected']}")
        print(f"  Actual  : {actual} -> {status}")

    print("\n" + "=" * 70)
