class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        hashmap = {}
        
        max_len = 0
        left = 0 
        right = 0
        cur_len = 0
        while right < len(s):
            char = s[right]
            if not hashmap.get(char) or hashmap.get(char) == 0:
                hashmap[char] = 1
                cur_len += 1
                max_len = max(max_len, cur_len)
            else:
                hashmap[s[right]] += 1
                while s[left] != char:
                    hashmap[s[left]] -= 1
                    left += 1
                hashmap[s[left]] -= 1
                left += 1
                cur_len = right - left + 1
            right += 1
        return max_len



                

        