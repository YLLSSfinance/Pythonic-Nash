import time as t

class order:
    def __init__(self, *args):
        if len(args) == 7:
            self.mpid, self.contract, self.contractSide, self.orderSide, self.price, self.qty, self.chg = args
            self.timestamp = round(1000 * t.time())
            if not self.chg(self.getExpenditure(True)):
                self.qty = 0
            
        if len(args) == 2:
            self.timestamp, self.mpid, self.contract, self.contractSide, self.orderSide, self.price, self.qty = args[0]
            self.chg = args[1]
        
        self.bookPrice = self.price if self.contractSide == 0 else 1000 - self.price
        self.bookSide = self.orderSide if self.contractSide == 0 else 1 - self.orderSide
            
    def getExpenditure(self, negative=False):
        coeff = -1 if negative else 1
        if self.orderSide == 0:
            return [self.price * self.qty * coeff]
        else:
            return [self.contract, self.contractSide, self.qty * coeff]
    
    def reduce(self, qty):
        if qty < 0:
            raise Exception('reduce quantity cannot be negative')
        
        if -qty < self.qty:
            if self.orderSide == 0:
                self.chg([self.price * qty])
            else:
                self.chg([self.contract, self.contractSide, qty])
    
    def remove(self):
        self.reduce(self.qty)
    
    def fill(self, price, qty):
        takerBenefit = abs(price - self.bookPrice) * qty
        self.chg([takerBenefit])
        print(takerBenefit)
        if self.orderSide == 0:
            self.chg([self.contract, self.contractSide, qty])
        else:
            self.chg([self.price, qty])
        self.qty -= qty
    
    def fillIncomingOrder(self, incomingOrder):
        if self.bookSide == incomingOrder.bookSide:
            return False
        if self.mpid == incomingOrder.mpid:
            self.remove()
            return None
        if self.bookSide == 0 and incomingOrder.bookPrice > self.bookPrice: return False
        if self.bookSide == 1 and incomingOrder.bookPrice < self.bookPrice: return False
        qty = min(incomingOrder.qty, self.qty)
        print(qty)
        self.fill(self.bookPrice, qty)
        incomingOrder.fill(self.bookPrice, qty)
    
    def serialize(self):
        return [self.timestamp, self.mpid, self.contract, self.contractSide, self.orderSide, self.price, self.qty]