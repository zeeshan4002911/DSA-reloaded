"""
Given the root of a binary tree, return the length of the diameter of the tree.

The diameter of a binary tree is the length of the longest path between any two nodes in a tree. This path may or may not pass through the root.

The length of a path between two nodes is represented by the number of edges between them.



Example 1:

Input: root = [1,2,3,4,5]
Output: 3
Explanation: 3 is the length of the path [4,2,1,3] or [5,2,1,3].

Example 2:

Input: root = [1,2]
Output: 1



Constraints:

    The number of nodes in the tree is in the range [1, 10^4].
    -100 <= Node.val <= 100

"""

import sys, os

sys.path.append(os.path.join(os.path.abspath(os.path.dirname(__file__)), ".."))
from binary_tree_helper import BinaryTree, BinaryTreeNode
from typing import Optional


class Solution:
    def diameter_binary_tree(self, root: Optional[BinaryTreeNode]) -> int:
        if root is None:
            return 0

        max_diameter = [0]
        self.height(root, max_diameter)
        return max_diameter[0]

    def height(self, node, max_diameter):
        if node is None:
            return 0

        l_height = self.height(node.left, max_diameter)
        r_height = self.height(node.right, max_diameter)
        diameter = l_height + r_height
        max_diameter[0] = max(max_diameter[0], diameter)
        return max(l_height, r_height) + 1


def main():
    arr = input("Enter tree in form of level order list: ").strip().split()
    arr = [None if val == "N" else val for val in arr]
    bt = BinaryTree()
    root = bt.build_tree(arr)

    soln = Solution()
    result = soln.diameter_binary_tree(root)
    print(result)


if __name__ == "__main__":
    main()
