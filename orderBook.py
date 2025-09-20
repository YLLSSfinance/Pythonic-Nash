from sortedcontainers import SortedListWithKey

class orderBook:
    def __init__(self, contract):
        self.book = (SortedListWithKey(key=lambda x:[-x.price, x.timestamp]), SortedListWithKey(key=lambda x:[x.price, x.timestamp]))
        self.contract = contract
        self.lastPrice = 0
    
    def addOrder(self, order):
        if not order.contract == self.contract:
            return False
        matchingSide = self.book[1 - order.bookSide]
        while True:
            if len(matchingSide) == 0:
                break
            matchingOrder = matchingSide[0]
            fill = matchingOrder.fillIncomingOrder(order)
            if matchingOrder.qty == 0:
                matchingSide.pop(0)
            if fill is False:
                break
        self.book[order.bookSide].add(order)
    
    def getDepth(self, side, maxPriceLevels, maxOrders):
        book = self.book[side]
        levels = {}
        for i, order in enumerate(book):
            if i > maxOrders:
                break
            if not order.bookPrice in levels:
                if len(levels.keys) == maxPriceLevels - 1:
                    break
                levels[order.bookPrice] = 0
            levels[order.bookPrice] += order.qty
        return levels

                