class Solution:
    def frequencySort(self, s: str) -> str:
        
        """
        use a Counter(s) first to have the chars: freq

        and then we go thru that entire counter to grab their freq and char, place inside a 2d array like
        freq,char, then we sort the entire arr and just output

        10 ms runtime beats 62%
        """

        freqs = Counter(s)
        a = []

        for char,freq in freqs.items():
            a.append([freq,char])

        a.sort(key=lambda x: x[0], reverse=True)
        outputs = []

        for freq, char in a:
            for _ in range(freq): 
                outputs.append(char)

        return "".join(outputs)
