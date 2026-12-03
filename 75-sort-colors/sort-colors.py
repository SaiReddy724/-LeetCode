class Solution:
    def sortColors(self, nums: list[int]) -> None:
        st,mid,end=0,0,len(nums)-1
        while mid<=end:
           if nums[mid]==1:
            mid=mid+1
           elif nums[mid]==0:
            nums[st],nums[mid]=nums[mid],nums[st]
            st=st+1
            mid=mid+1
           else:
            nums[end],nums[mid]=nums[mid],nums[end]
            end=end-1  
           


        