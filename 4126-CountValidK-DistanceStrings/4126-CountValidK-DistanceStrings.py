class Solution:
    def countValidStrings(self, n: int, k: int) -> int:

        MOD = 10**9 + 7

        """
        so its either 25 or 26

        say that n = 5, k = 2

        26 26 25 25 25

        or n = 7, k = 4

        26 26 26 26 25 25 25

        using 1-indexed idea, from kth and on, its guaranteed to have a restriction (only 25)

        learned mid contest that pow functions have a MOD argument built into it that i could use so thjats pretty cool, originally did manual modding and multiplying w loops
        """

        ans = 1

        ans *= pow(26, k, MOD)

        ans *= pow(25, n-k, MOD)

        return ans % MOD
