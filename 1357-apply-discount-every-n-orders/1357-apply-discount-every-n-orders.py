class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.count=0
        self.discount=discount
        self.n=n
        self.price=dict(zip(products,prices))
    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count+=1
        total=0
        for p,q in zip(product,amount):
            total+=self.price[p]*q
        if self.count %self.n==0:
            total-=total*self.discount/100
        return total
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)