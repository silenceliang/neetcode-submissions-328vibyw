class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        N = len(s)
        freq = [0] * 26
        maximum_freq = 0
        for r in range(N):
            idx = ord(s[r]) - ord('A')
            freq[idx] += 1
            maximum_freq = max(maximum_freq, freq[idx])
            while r-l+1-maximum_freq > k:
                idx = ord(s[l]) - ord('A')
                freq[idx] -= 1
                l += 1
        return N - l