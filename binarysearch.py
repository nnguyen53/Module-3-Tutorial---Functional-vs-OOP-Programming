class Solution:
    def binarysearch(self, arr, k):
        low, high = 0, len(arr) - 1
        result = -1  

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] == k:
                result = mid      
                high = mid - 1    
            elif arr[mid] < k:
                low = mid + 1     
            else:
                high = mid - 1    

        return result

#test and print

self = Solution()
k = 4
arr = [1, 2, 3, 4, 5]
print(self.binarysearch(arr, k))
            