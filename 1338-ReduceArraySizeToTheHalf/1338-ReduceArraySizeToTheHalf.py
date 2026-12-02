class Solution:
    def minSetSize(self, arr: list[int]) -> int:
        
        freqs = Counter(arr)

        a = []

        for item, freq in freqs.items():
            a.append(freq)

        a.sort(reverse=True)
        half = len(arr)//2

        total = 0

        for i in range(len(arr)):
            total += a[i]

            if total >= half:
                print(total, half)
                return i+1

        return -1
            



        
