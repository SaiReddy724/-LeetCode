class Solution {
    public int[] twoSum(int[] number, int target) {
        int left=0;
        int rigth=number.length-1;
        while(left<rigth){
            int sum=number[left]+number[rigth];
            if(sum==target){
                return new int[]{left+1,rigth+1};
            }
            else if(sum<target){
                left++;
            }
            else{
                rigth--;
            }

        }
       return new int[]{-1,-1};
        
    }
}