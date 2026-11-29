class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        
        """
        binary search to the closest location in the array itself

        11 ms runtime beats 52%
        """

        n = len(arr)

        def find(x):
            l, r = 0, len(arr) - 1

            while l < r:
                m = l + (r-l)//2
                if arr[m] == x:
                    return m
                if arr[m] > x:
                    r = m
                else:
                    l = m+1
            return l

        closest = find(x)
        print(closest)

        # from here, we expand from closest to both ends, or even easier, we just go on both sides to grab k from each
        # so we dont have to handle boundaries and we combine then cut

        l,r = closest-1, closest
        outputs = []

        for i in range(k):
            if r > n-1:
                outputs.append(arr[l])
                l -= 1
            elif l < 0:
                outputs.append(arr[r])
                r += 1
            else:
                if abs(arr[l] - x) <= abs(arr[r] - x):
                    outputs.append(arr[l])
                    l -= 1
                else:
                    outputs.append(arr[r])
                    r += 1

        return sorted(outputs)
