class Cashier:

    """
    my midn defaulted to clickign on the topics tab and got unnecessary hints geeg, think was able to come to hash table anyways though

    20 ms runtime beats 92%
    """

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.d = discount
        self.count = 1
        self.items = {}

        for i in range(len(products)):
            self.items[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = 0

        for i in range(len(product)):
            bill += self.items[product[i]] * amount[i]

        if self.count % self.n == 0:
            bill *= ((100-self.d) / 100)

        self.count += 1

        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
