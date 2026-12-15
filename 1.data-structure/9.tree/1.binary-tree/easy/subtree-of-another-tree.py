"""
Given the roots of two binary trees root and subRoot, return true if there is a subtree of root with the same structure and node values of subRoot and false otherwise.

A subtree of a binary tree tree is a tree that consists of a node in tree and all of this node's descendants. The tree tree could also be considered as a subtree of itself.



Example 1:

Input: root = [3,4,5,1,2], subRoot = [4,1,2]
Output: true

Example 2:

Input: root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2]
Output: false



Constraints:

    The number of nodes in the root tree is in the range [1, 2000].
    The number of nodes in the subRoot tree is in the range [1, 1000].
    -10^4 <= root.val <= 10^4
    -10^4 <= subRoot.val <= 10^4

"""

import os, sys

sys.path.append(os.path.join(os.path.abspath(os.path.dirname(__file__)), ".."))
from binary_tree_helper import BinaryTree, BinaryTreeNode


class Solution:
    def is_sub_tree(
        self, root: BinaryTreeNode | None, subRoot: BinaryTreeNode | None
    ) -> bool:
        if root is None:
            return False

        l_res = self.is_sub_tree(root.left, subRoot)
        r_res = self.is_sub_tree(root.right, subRoot)

        local_res = False
        if root.data == subRoot.data:
            # Doing identical tree check in case the root is matching with sub tree root
            local_res = self._is_same_tree(root, subRoot)

        res = local_res or l_res or r_res
        return res

    def _is_same_tree(self, p: BinaryTreeNode | None, q: BinaryTreeNode | None) -> bool:
        if p is None and q is None:
            return True

        if (p is None and q is not None) or (p is not None and q is None):
            return False

        l_res = self._is_same_tree(p.left, q.left)
        r_res = self._is_same_tree(p.right, q.right)

        local_res = p.data == q.data
        res = local_res and l_res and r_res
        return res


def main():
    arr1 = input("Enter tree 1 in form of level order list: ").strip().split()
    arr2 = input("Enter tree 2 in form of level order list: ").strip().split()
    bt = BinaryTree()
    root1 = bt.build_tree(arr1)
    root2 = bt.build_tree(arr2)

    soln = Solution()
    result = soln.is_sub_tree(root1, root2)
    print(result)


if __name__ == "__main__":
    main()
