class Solution {
   public int missingNumber(int[] nums) {
        int n=nums.length;
        int i=0;
        //Cyclic sort.
        while(i<n)
        {

            int correctIndex=nums[i];

            if(nums[i]<n && nums[i]!=i  )
            {
                swap(nums,i,correctIndex);
            }else  i++;
        }
        //searching
        for(int j = 0; j <n; j++)
        {
            if(nums[j]!=j)
                return j;
        }
        return n;
    }
    public void swap(int[] arr,int a,int b)
    {
        int temp=arr[a];
        arr[a]=arr[b];
        arr[b]=temp;
    }
}
