#include <vector>
class Solution {
public:
    int majorityElement(std::vector<int>& nums) {
        int count = 0;
        int answer = 0;

        for (int num : nums) {
            if (count == 0) {
                answer = num;
            }
            if (num == answer) {
                count++;
            } else {
                count--;
            }
        } 
        
        return answer;
    }
};