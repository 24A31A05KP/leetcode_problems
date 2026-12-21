class Solution:
    def accountBalanceAfterPurchase(self, purchaseAmount: int) -> int:
        round=((purchaseAmount+5)//10)*10
        return 100-round