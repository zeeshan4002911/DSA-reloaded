"""
Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets.



Example 1:

Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation:
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].
Notice that the order of the output and the order of the triplets does not matter.

Example 2:

Input: nums = [0,1,1]
Output: []
Explanation: The only possible triplet does not sum up to 0.

Example 3:

Input: nums = [0,0,0]
Output: [[0,0,0]]
Explanation: The only possible triplet sums up to 0.



Constraints:

    3 <= nums.length <= 3000
    -10^5 <= nums[i] <= 10^5
"""


class Solution:
    def three_sum(self, nums: list[int]) -> list[list[int]]:
        result = []
        nums_sorted = sorted(nums)
        size = len(nums)
        for i in range(size):
            # nums consist only positive numbers, hence sum of three can not be zero
            if nums_sorted[i] > 0:
                break

            # Skipping duplicate value for first number
            if i > 0 and nums_sorted[i] == nums_sorted[i - 1]:
                continue

            # for every ith number we need to find sum of j and k which makes sum of three zero
            j, k = i + 1, size - 1
            while j < k:
                sum = nums_sorted[i] + nums_sorted[j] + nums_sorted[k]
                if sum == 0:
                    result.append([nums_sorted[i], nums_sorted[j], nums_sorted[k]])
                    j += 1
                    k -= 1

                    # Skipping duplicate for second number
                    while nums_sorted[j] == nums_sorted[j - 1] and j < k:
                        j += 1

                elif sum < 0:
                    j += 1
                else:
                    k -= 1
        return result


def main():
    nums = input("Enter the nums: ").strip().replace(",", " ").split()
    nums = list(map(int, nums))
    print(Solution().three_sum(nums))


if __name__ == "__main__":
    main()
