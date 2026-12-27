"""
Given an array of points where points[i] = [xi, yi] represents a point on the X-Y plane and an integer k, return the k closest points to the origin (0, 0).

The distance between two points on the X-Y plane is the Euclidean distance (i.e., √(x1 - x2)2 + (y1 - y2)2).

You may return the answer in any order. The answer is guaranteed to be unique (except for the order that it is in).



Example 1:

Input: points = [[1,3],[-2,2]], k = 1
Output: [[-2,2]]
Explanation:
The distance between (1, 3) and the origin is sqrt(10).
The distance between (-2, 2) and the origin is sqrt(8).
Since sqrt(8) < sqrt(10), (-2, 2) is closer to the origin.
We only want the closest k = 1 points from the origin, so the answer is just [[-2,2]].

Example 2:

Input: points = [[3,3],[5,-1],[-2,4]], k = 2
Output: [[3,3],[-2,4]]
Explanation: The answer [[-2,4],[3,3]] would also be accepted.



Constraints:

    1 <= k <= points.length <= 10^4
    -10^4 <= xi, yi <= 10^4

"""

import heapq
from math import sqrt


class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        max_heap = []
        x2, y2 = [0, 0]

        for point in points:
            x1, y1 = point
            d = (x1 - x2) ** 2 + (y1 - y2) ** 2
            d = sqrt(d)

            # Using max heap approach to have k size heap
            heapq.heappush(max_heap, (-d, point))
            if len(max_heap) > k:
                heapq.heappop(max_heap)

        result = []
        while max_heap:
            result.append(heapq.heappop(max_heap)[1])
        return result


def main():
    points = input("Enter points: ").strip().split()
    points = [int(val.split(",")[0]) for val in points]
    k = int(input("Enter value of k: ").strip())
    soln = Solution()
    print(soln.kClosest(points, k))


if __name__ == "__main__":
    main()
