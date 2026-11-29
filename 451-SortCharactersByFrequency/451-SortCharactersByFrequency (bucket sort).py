class Solution:
    def frequencySort(self, s: str) -> str:
        
        """
        bucket sort try

        originally tried to just make 62 buckets straight off of input s but realized it was hard to work with their ascii
        since it's quite split up. in the end got a hint and knew to use the frequency as bucket index

        leetcode said this would be faster and yes this has a better tc (nlogk) but in this scenario 26+26+10 is less efficient
        because it makes so many extra buckets, and pythons native sort is already quite good

        30 ms runtime beats 14%
        """

        freqs = Counter(s)
        n = len(s) + 1

        buckets = [ [] for _ in range(n) ]

        for char, freq in freqs.items():
            buckets[freq].append(char)

        outputs = []

        for i in range(n-1, -1, -1):
            for char in buckets[i]:
                outputs.append(char*i)

        return "".join(outputs)



        
