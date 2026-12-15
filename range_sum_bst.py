'''
938 Range Sum of BST
https://leetcode.com/problems/range-sum-of-bst/description/

Given the root node of a binary search tree and two integers low and high, return the sum of values of all nodes with a value in the inclusive range [low, high].

Example 1:
Input: root = [10,5,15,3,7,null,18], low = 7, high = 15
Output: 32
Explanation: Nodes 7, 10, and 15 are in the range [7, 15]. 7 + 10 + 15 = 32.

Example 2:
Input: root = [10,5,15,3,7,13,18,1,null,6], low = 6, high = 10
Output: 23
Explanation: Nodes 6, 7, and 10 are in the range [6, 10]. 6 + 7 + 10 = 23.

Constraints:
The number of nodes in the tree is in the range [1, 2 * 10^4].
1 <= Node.val <= 10^5
1 <= low <= high <= 10^5
All Node.val are unique.

Solution:
1. DFS
Initialize sum = 0. Traverse tree using DFS. At each node, if node.val is within [low, high] range, add it to the sum.
Time: O(N) on every run, Space: O(H)

2. DFS with constraints
We call the left recursive call only if root.val >= low
We call the right recursive call only if root.val <= high
Time: O(N) only in worst case, Space: O(H)
'''
from binary_tree import *
from typing import Optional

def rangeSumBST_1(root: Optional[TreeNode], low: int, high: int) -> int:
    '''
        DFS traversal w/o constraints: Travel every node of the BST
        w/o checking the BST property at each node (left of subtree < root.val and right of subtree > root.val).
    '''
    def dfs(curr, low, high):
        nonlocal sum
        if not curr:
            return None

        if low <= curr.val <= high:
            sum += curr.val
        dfs(curr.left, low, high)
        dfs(curr.right, low, high)

    if not root:
        return 0
    sum = 0
    dfs(root, low, high)
    return sum

def rangeSumBST_2(root: Optional[TreeNode], low: int, high: int) -> int:
    '''
        DFS traversal w/ constraints: Travel every node of the BST
        by using the BST property at each node:
        If root.val < low, go only right (skip left).
        If root.val > high, go only left (skip right).
        If root.val within [low, high], add root.val to sum. Go left. Go right.
    '''
    def dfs(root):
        nonlocal total
        if not root:
            return

        if root.val < low:
            dfs(root.right)
        elif root.val > high:
            dfs(root.left)
        else:
            # At this point, high >= root.val >= low
            total += root.val
            dfs(root.left)
            dfs(root.right)

    if not root:
        return 0

    total = 0
    dfs(root)
    return total

def run_tests():
    tests = [([10,5,15,3,7,None,18], 7, 15, 32),
             ([10,5,15,3,7,13,18,1,None,6], 6, 10, 23),
    ]
    for test in tests:
        root, low, high, ans = test[0], test[1], test[2], test[3]
        print(f"\nroot = {root}")
        print(f"range = [{low}, {high}]")
        tree=build_tree_level_order(root)
        tree.display()
        for method in [1, 2]:
            if method == 1:
                sum = rangeSumBST_1(tree, low, high)
            elif method == 2:
                sum = rangeSumBST_2(tree, low, high)
            print(f"\nMethod {method}: Range Sum = {sum}")
            passed = (ans == sum)
            assert passed == True, f"Test case failed"
            print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()
