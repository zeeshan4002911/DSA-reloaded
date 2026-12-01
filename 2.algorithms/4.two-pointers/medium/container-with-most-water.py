"""
You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container.



Example 1:

Input: height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.

Example 2:

Input: height = [1,1]
Output: 1

Constraints:

    n == height.length
    2 <= n <= 10^5
    0 <= height[i] <= 10^4
"""

"""
Hint: If heights[i] is smaller, then any future container using index i will have a smaller width,
     and its height is still at most heights[i]. So it cannot produce a larger area than the current pair.
"""

class Solution:
    def max_area(self, height: list[int]) -> int:
        global_max = 0
        i, j = 0, len(height) - 1

        while i < j:
            x_axis = j - i
            y_axis = min(height[i], height[j])
            local_max = x_axis * y_axis
            global_max = max(local_max, global_max)

            if height[i] < height[j]:
                i += 1
            else:
                j -= 1

        return global_max


def main():
    height = input("Enter the height: ").strip().replace(",", " ").split()
    height = list(map(int, height))
    print(Solution().max_area(height))


if __name__ == "__main__":
    main()
