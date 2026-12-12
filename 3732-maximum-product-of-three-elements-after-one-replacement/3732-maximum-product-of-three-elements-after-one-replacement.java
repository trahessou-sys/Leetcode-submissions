class Solution {
    public long maxProduct(int[] nums) {
        long a=-1;
        long b=-1;
        for(int i :nums){
            if(Math.abs((long)i)>a){
                b=a;
                a=Math.abs((long) i);
            }else if(Math.abs((long)i)>b){
                b=Math.abs((long) i);
            }
        }
        if(a==0||b==0){return 0;}
        return a*b*100_000;
    }
}