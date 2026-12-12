long long maxProduct(int* nums, int numsSize) {
    long long a=-1;
    long long b=-1;
    for(int i=0;i<numsSize;i++){
        long long t=llabs((long long)nums[i]);
        if(t>a){
            b=a;
            a=t;
        }else if(t>b){
            b=t;
        }
    }
    return (a==0||b==0)? 0 : a*b*100000;
}