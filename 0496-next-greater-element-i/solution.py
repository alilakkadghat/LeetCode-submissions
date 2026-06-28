from collections import deque
class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        st=deque()
        nge={}

        for num in reversed(nums2):

            while st and st[-1]<= num: #while st is not empty and st.top<num
                st.pop()

            nge[num]=-1 if not st else st[-1] # st=-1 if st is empty else st.top
            st.append(num)

        return [nge[num]for num in nums1]
