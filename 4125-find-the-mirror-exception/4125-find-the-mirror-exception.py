class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        n = set(nums)
        for elem in n:
            if int(str(elem)[::-1]) not in n:
                return elem
        return -1