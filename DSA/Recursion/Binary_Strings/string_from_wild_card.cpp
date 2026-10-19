#include <iostream>
#include <vector>
#include <string>

using namespace std;

void helper(string& s, int index, vector<string>&result){
    if(index == s.size()){
        result.push_back(s);
        return;
    }
    
    if(s[index]== '?'){
        s[index]='0';
        helper(s, index+1, result);
        s[index]='1';
        helper(s, index+1, result);
        s[index]='?'; // backtrack to original state
    }
    else{
        helper(s, index+1, result);
    }

}
vector<string> find_all_possibilities(string s) {
    /*
     * Write your code here.
     */
     vector<string>result;
     helper(s, 0, result);
     return result;

}

int main() {
    for (const auto& s : find_all_possibilities("1?0?")) {
        cout << s << endl;
    }
    for (const auto& s : find_all_possibilities("??")) {
        cout << s << endl;
    }
    return 0;
}