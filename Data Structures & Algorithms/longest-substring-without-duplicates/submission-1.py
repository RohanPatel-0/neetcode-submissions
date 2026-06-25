class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left = 0
        right = 0
        
        hashmap = {}
        max_len = 0
        cur_len = 0
        while right < len(s):
            if not hashmap.get(s[right]) or hashmap[s[right]] == 0:
                hashmap[s[right]] = 1
                cur_len += 1
                max_len = max(max_len, cur_len)
            else:
                hashmap[s[right]] += 1
                while hashmap[s[right]] > 1:
                    hashmap[s[left]] -= 1
                    left += 1
                print(hashmap)
                print(cur_len)
                print(max_len)
                cur_len = right - left + 1
                print(cur_len)
            right += 1
        return max_len

                

        