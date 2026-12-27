"""
Given the root of a binary search tree, and an integer k, return the kth smallest value (1-indexed) of all the values of the nodes in the tree.



Example 1:

Input: root = [3,1,4,null,2], k = 1
Output: 1

Example 2:

Input: root = [5,3,6,2,4,null,null,1], k = 3
Output: 3



Constraints:

    The number of nodes in the tree is n.
    1 <= k <= n <= 10^4
    0 <= Node.val <= 10^4

"""

import sys, os

sys.path.append(os.path.join(os.path.abspath(os.path.dirname(__file__)), ".."))
from binary_tree_helper import BinaryTree, BinaryTreeNode as TreeNode

from collections import deque


class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        stack = deque()
        stack.append(root)
        curr = root

        # BST property - Inorder of BST is always in sorted order
        while curr is not None or stack:
            # In-order traversal
            while curr is not None:
                stack.append(curr)
                curr = curr.left

            curr = stack.pop()

            k -= 1
            if k == 0:
                return curr.val

            # Move to right subtree
            curr = curr.right

        return -1


def main():
    arr = input("Enter tree in form of level order list: ").strip().split()
    arr = [None if val == "N" else val for val in arr]
    bt = BinaryTree()
    root = bt.build_tree(arr)
    # bt.print_tree()

    soln = Solution()
    result = soln.kthSmallest(root)
    print(result)


if __name__ == "__main__":
    main()
