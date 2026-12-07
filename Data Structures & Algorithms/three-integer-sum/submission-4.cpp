class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        std::sort(nums.begin(), nums.end());
        std::vector<std::vector<int>> result;

        for(int i =0 ; i < nums.size(); i++){
            int a = nums[i];

            if(i > 0 && nums[i-1] == a){
                continue;
            }

            int l = i+1;
            int r = nums.size() - 1;
            while (l < r){
                int threesum = a + nums[l] + nums[r];
                if (threesum > 0){
                    r-=1;
                }
                else if(threesum < 0){
                    l+=1;
                }
                else{
                    result.push_back({a, nums[l], nums[r]});
                    l+=1;

                    while (l< r && nums[l] == nums[l-1]){
                        l+=1;
                    }
                }
            }

        }
        return result;
    }
};
