class Solution {
    public boolean isPalindrome(int x) {
           int copy=x;
             x=Math.abs(x);
        int rev=0;

        while(x>0){
           int d=x%10;
             if(rev>214748364 ||(rev==214748364 &&d>7))
             return false;
             rev=rev*10+d;
            x=x/10;
        }
        
        int result=rev;
        if(result==copy)
        return true;
        else 
        return false;
    }
}
