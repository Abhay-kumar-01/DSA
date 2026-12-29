class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        arr.sort()
        step = arr[1] - arr[0]
        return all(b - a == step for a, b in zip(arr, arr[1:]))