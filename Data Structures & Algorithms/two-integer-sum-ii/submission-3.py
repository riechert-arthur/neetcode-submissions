class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers) 
        l, r = 0, n - 1

        while l < r:
            curr_sum = numbers[l] + numbers[r]
            diff = target - curr_sum

            if diff < 0:
                r -= 1
            elif diff > 0:
                l += 1
            else:
                break

        return [l + 1, r + 1]