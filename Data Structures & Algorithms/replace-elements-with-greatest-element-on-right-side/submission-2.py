class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        
        rigthMax = -1

        for i in range(len(arr) - 1, -1, -1):
            newMax = max(rigthMax, arr[i])
            arr[i] = rigthMax
            rigthMax = newMax
        return arr