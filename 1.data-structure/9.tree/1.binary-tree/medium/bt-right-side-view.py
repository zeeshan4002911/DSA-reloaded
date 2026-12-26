"""
Given the root of a binary tree, imagine yourself standing on the right side of it, return the values of the nodes you can see ordered from top to bottom.



Example 1:

Input: root = [1,2,3,null,5,null,4]

Output: [1,3,4]

Explanation:

Example 2:

Input: root = [1,2,3,4,null,null,null,5]

Output: [1,3,4,5]

Explanation:

Example 3:

Input: root = [1,null,3]

Output: [1,3]

Example 4:

Input: root = []

Output: []



Constraints:

    The number of nodes in the tree is in the range [0, 100].
    -100 <= Node.val <= 100

"""

import sys, os

sys.path.append(os.path.join(os.path.abspath(os.path.dirname(__file__)), ".."))
from binary_tree_helper import BinaryTree, BinaryTreeNode

from collections import deque


class Solution:
    def right_side_view(self, root: BinaryTreeNode | None) -> list[int]:
        if root is None:
            return []

        result = []
        queue = deque()
        queue.append((root, 0))

        # Level order traversal from right side
        while queue:
            curr, level_num = queue.popleft()

            # Increasing space of result based on depth of tree
            if len(result) <= level_num:
                result.append(None)
            # Inserting of first value for every level
            if result[level_num] is None:
                result[level_num] = curr.data

            if curr.right:
                queue.append((curr.right, level_num + 1))
            if curr.left:
                queue.append((curr.left, level_num + 1))

        return result


def main():
    arr = input("Enter tree in form of level order list: ").strip().split()
    arr = [None if val == "N" else val for val in arr]
    bt = BinaryTree()
    root = bt.build_tree(arr)
    # bt.print_tree()

    soln = Solution()
    result = soln.right_side_view(root)
    print(result)


if __name__ == "__main__":
    main()
