"""
Given the root of a binary tree, determine if it is a valid binary search tree (BST).

A valid BST is defined as follows:

    The left subtree of a node contains only nodes with keys strictly less than the node's key.
    The right subtree of a node contains only nodes with keys strictly greater than the node's key.
    Both the left and right subtrees must also be binary search trees.



Example 1:

Input: root = [2,1,3]
Output: true

Example 2:

Input: root = [5,1,4,null,null,3,6]
Output: false
Explanation: The root node's value is 5 but its right child's value is 4.



Constraints:

    The number of nodes in the tree is in the range [1, 10^4].
    -2^31 <= Node.val <= 2^31 - 1

"""

import sys, os

sys.path.append(os.path.join(os.path.abspath(os.path.dirname(__file__)), ".."))
from binary_tree_helper import BinaryTree, BinaryTreeNode as TreeNode

from collections import deque


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        node = root
        stack = deque()
        stack.append((-float("inf"), node, float("inf")))

        while stack:
            min_val, curr, max_val = stack.pop()

            # Condition to check BST
            if not (min_val < curr.val < max_val):
                return False

            if curr.right:
                stack.append((curr.val, curr.right, max_val))
            if curr.left:
                stack.append((min_val, curr.left, curr.val))

        return True


def main():
    arr = input("Enter tree in form of level order list: ").strip().split()
    arr = [None if val == "N" else val for val in arr]
    bt = BinaryTree()
    root = bt.build_tree(arr)
    # bt.print_tree()

    soln = Solution()
    result = soln.isValidBST(root)
    print(result)


if __name__ == "__main__":
    main()
