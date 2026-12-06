"""
[0,2,3,6] target = 6

6 - 1
6 - 2 = 4
    (1) (3)
6 - 6 = 0
    (3) (0)

[idxOfCurr, idxOfDiff]
[idxOfDiff, idxOfCurr]

1 : 0
2 : 1
3 : 2
4 : 3

Map elements to idx
Calculate diff between target and current element
    If diff in map and diff(idx) != curr(idx), return the pair w/ the smaller idx first

S: O(n) -> Mapping n elements 
T: O(n) -> Iterating through n elements and making constant time ops

[0,2,3,6] target = 6 pos
[1,4]

[1,2,3,4] target = 4 edge
[1,3]

[0,2,3,6] target = 6 pos
[0,4]

"""


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0, len(numbers) - 1
        while i < j:
            summed = numbers[i] + numbers[j]
            if summed > target:
                j -= 1
            elif summed < target:
                i += 1
            else:
                return [i + 1,j + 1]

        