from order import order

class account:
    def __init__(self, mpid, contracts):
        self.nash = 100000
        self.contracts = {}
        self.orders = {}
        self.orderID = 0
        self.globalContractData = instruments
        self.mpid = mpid
    
    def serialize(self):
        orders = {orderID: order.serialize() for orderID, order in self.orders.items()}
        serializedData = {'mpid':self.mpid, 'nash':self.nash, 'contracts':self.contracts, 'orderID':self.orderID, 'orders':orders}
        return serializedData
    
    def fromSerial(self, serialData):
        self.nash = int(serialData['nash'])
        self.mpid = str(serialData['mpid'])
        self.contracts = serialData['contracts']
        self.orderID = serialData['orderID']
        self.orders = {ordrID: order(ordr, self.chg) for ordrID, ordr in serialData['orders'].items()}
    
    def logEntry(self, contract, contractSide, fillSide, price, qty):
        if not contract in self.entryExits:
            self.entryExits[contract] = ([[0, 0], [0, 0]], [[0, 0], [0, 0]])
        fillData = self.entryExits[contract][contractSide][fillSide]
        fillData[0] += qty
        fillData[1] += price * qty
    
    def getOrders(self):
        return self.orders.keys()
                
    def chg(self, chg):
        print(self.mpid, chg)
        if len(chg) == 1:
            nashChg = chg[0]
            if -nashChg < self.nash:
                self.nash += nashChg
                return True
            return False
        if len(chg) == 3:
            contract, side, change = chg
            if not contract in self.contracts:
                if change < 0:
                    return False
                self.contracts[contract] = [0, 0]
            if -change < self.contracts[contract][side]:
                self.contracts[contract][side] += change
                return True
            return False
    
    def removeOrder(self, orderID):
        if orderID in self.orders:
            self.orders[orderID].remove()
            del self.orders[orderID]
    
    def cxl(self, contract=None):
        for orderID, order in self.orders.items():
            if contracts==None or order.contract == contract:
                self.removeOrder(orderID)
    
    def resolveContract(self, contractName, resolutionValue):
        if contractName in self.contracts:
            contracts = self.contracts[contractName]
            self.chg([contracts[0] * resolutionValue + contracts[1] * (1000 - resolutionValue)])
        
    def placeOrder(self, contract, contractSide, orderSide, price, qty):
        addOrder = order(self.mpid, contract, contractSide, orderSide, price, qty, self.chg)
        if addOrder:
            self.orderID += 1
            self.orders[self.orderID] = addOrder
            return self.orders[self.orderID]
            