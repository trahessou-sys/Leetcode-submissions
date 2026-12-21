class Solution {
    public long subArrayRanges(int[] nums) {
        long r=0;
        
        for(int i=0;i<nums.length;i++){
            int small=nums[i];
            int la=nums[i];
            for(int j=1;j<nums.length-i;j++){
                small=(nums[i+j]<small)? nums[i+j] : small;
                la=(nums[i+j]>la)? nums[i+j]:la;
                r+=la-small;
            }
        }
        return r;
    }
}