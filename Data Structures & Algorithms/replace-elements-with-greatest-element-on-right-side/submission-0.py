class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        grtst = arr[-1]
        for i in range(len(arr) - 1, -1, -1):
            if arr[i] < grtst:
                arr[i] = grtst
            elif arr[i] > grtst:
                tmp = arr[i]
                arr[i] = grtst
                grtst = tmp

        arr[-1] = -1
        return arr
