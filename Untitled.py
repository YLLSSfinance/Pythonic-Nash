
from account import account
from orderBook import orderBook
import json

class nash:
    def __init__(self):
        self.users = {}
        self.contracts = {}
        self.books = {}
        
    def serialize(self):
        serializedUsers = {username:user.serialize() for username, user in self.users.items()}
        data = {'users':serializedUsers, 'contracts':self.contracts}
        with open('output.json', 'w') as f:
            json.dump(data, f, indent=4)
    
    def fromSerial(self, serialData):
        users = serialData['serializedUsers']
        self.users = {}
        for username, user in self.users:
            self.users[username] = account(username, self.contracts)
            self.users[username].fromSerial(user)
    
    def loadAllOrders(self):
        self.books = {}
        for user in self.users.values():
            for order in user.orders:
                self.loadOrderToBook(order)
        
    def createUser(self, userID):
        if not userID in self.users:
            self.users[userID] = account(userID, self.contracts)
    
    def createContract(self, contractName):
        if not contractName in self.contracts:
            self.contracts[contractName] = {}
    
    def resolveContract(self, contract, resolutionValue):
        val = abs(resolutionValue)
        if val < 0 or val > 1000:
            return False
        for user in self.users.values():
            user.resolveContract(contract, val)
    
    def addOrder(self, userID, instrument, instrumentSide, orderSide, price, qty):
        if userID in self.users and instrument in self.contracts:
            self.users[userID].placeOrder(instrument, instrumentSide, orderSide, price, qty)
    
    def loadOrderToBook(self, order):
        if not order.contract in self.books:
            self.books[instrument] = orderBook(instrument)
        self.books[instrument].addOrder(order)