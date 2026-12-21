class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)
        for i, word in enumerate(strs):
            prefix = ""
            freq = Counter(word)
            for i in range(26):
                char = chr(ord('a') + i)
                if char in freq:
                    prefix += char + str(freq[char])
            group[prefix].append(word)
        
        return list(group.values())