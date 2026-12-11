class Solution {
    public int minimumAverageDifference(int[] nums) {
        long min=Integer.MAX_VALUE;
        int r=0;
        long gauche=0;
        long droite=0;
        for(int i=0;i<nums.length;i++){
            droite+=nums[i];
        }
        for(int i=0;i<nums.length;i++){
            gauche+=nums[i];
            droite-=nums[i];
            int l= (nums.length-i-1==0)? 1 : nums.length-i-1;
            long temp = Math.abs(gauche/(i+1) - droite/l);
            r=(temp<min)? i : r;
            min=(temp<min)? temp : min;
            
        }
        return r;
    }
}