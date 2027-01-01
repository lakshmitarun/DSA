class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        left=0
        right=0
        arr=[]
        while left<len(nums1) and right<len(nums2):
            if nums1[left][0]==nums2[right][0]:
                id_=nums1[left][0]
                value=nums1[left][1]+nums2[right][1]
                arr.append([id_,value])
                left+=1
                right+=1
            elif nums1[left][0]<nums2[right][0]:
                arr.append(nums1[left])
                left+=1
            else:
                arr.append(nums2[right])
                right+=1
        while left<len(nums1):
            arr.append(nums1[left])
            left+=1
        while right<len(nums2):
            arr.append(nums2[right])
            right+=1
        return arr