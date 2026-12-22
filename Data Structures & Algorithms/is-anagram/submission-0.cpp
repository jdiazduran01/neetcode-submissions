using namespace std;
class Solution {
public:
    bool isAnagram(string s, string t) {
        unordered_map<char, int> wordmap;
        int countS;
        int countT;
        if(s.size() != t.size()){
            return false;
        }

        for(int i = 0; i< s.size(); i++){
            wordmap[s[i]]++;
        }

        for(int j = 0; j<t.size(); j++){
            wordmap[t[j]]--;
            if (wordmap[t[j]] < 0){
                return false;
            }
        }
        return true;
    }
};
