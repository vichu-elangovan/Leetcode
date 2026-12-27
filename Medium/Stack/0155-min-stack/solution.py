"""
155. Min Stack  (Medium)
https://leetcode.com/problems/min-stack/

Approach
--------
Design a stack that supports push, pop, top and getMin, all in O(1).
Finding the minimum by scanning would be O(n), so keep a second stack:
- stack:     the normal values.
- min_stack: min_stack[i] = the smallest value among stack[0..i],
             i.e. the minimum at that depth.
- push(val): add val to stack. For min_stack, add min(val, current min)
  (or val itself if it is the first element). Push on EVERY push, so both
  stacks always have the same height.
- pop(): pop from both stacks. The minimum of the remaining elements is
  already sitting on top of min_stack.
- top():    stack[-1]
- getMin(): min_stack[-1]
- Duplicates of the minimum are safe: each push has its own min entry.

Time:  O(1) for every operation
Space: O(n) - the extra stack
"""


class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)

        if not self.min_stack:
            self.min_stack.append(val)
        else:
            self.min_stack.append(min(val, self.min_stack[-1]))

    def pop(self):
        self.stack.pop()
        self.min_stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.min_stack[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(val)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()


# --- Solved example --------------------------------------------------------
# push(-2): stack = [-2]          min_stack = [-2]
# push(0):  stack = [-2, 0]       min_stack = [-2, -2]    (min(0, -2) = -2)
# push(-3): stack = [-2, 0, -3]   min_stack = [-2, -2, -3] (min(-3, -2) = -3)
# getMin(): min_stack[-1] = -3
# pop():    stack = [-2, 0]       min_stack = [-2, -2]
# top():    stack[-1] = 0
# getMin(): min_stack[-1] = -2    (the old minimum is back, no rescanning)

if __name__ == "__main__":
    s = MinStack()
    s.push(-2)
    s.push(0)
    s.push(-3)
    print(s.getMin())   # -3
    s.pop()
    print(s.top())      # 0
    print(s.getMin())   # -2

    s = MinStack()
    s.push(1)
    s.push(1)
    s.pop()
    print(s.getMin())   # 1  (the duplicate minimum survives)
