from typing import Callable, Dict
import cbpro
import json
import time
import json
from settings import Settings


class CoinbaseAPI:
    pubClient: cbpro.PublicClient = None
    authClient: cbpro.AuthenticatedClient = None
    log: Callable[[str],None] = None
    currency: str = None
    settings: Settings = None
    currencyQuoteInfo: Dict[str,Dict[str, float]] = {}
    sleepTime = 0.3

    def __init__(self, settings: Settings, logger: Callable[[str],None] = None):
        self.pubClient = cbpro.PublicClient()
        self.authClient = cbpro.AuthenticatedClient(settings.coinbaseKey, settings.coinbaseSecret, settings.coinbasePass)

        if (logger != None):
            self.log = logger
        else:
            self.log = lambda x:print(x)


    def setCurrency(self, currency: str):
        if (type(currency) is not str):
            self.log(f"Error: Currency '{currency}' is not valid")
            return
        self.currency = currency


    def getBalance(self, currencyName: str):
        time.sleep(self.sleepTime)
        accounts = self.authClient.get_accounts()
        if ('balance' not in accounts[0]):
            self.log(f"Error: getAccounts returned {json.dumps(accounts)}")
        currentBalance = [x['balance'] for x in accounts if x['currency'] == currencyName]
        if (len(currentBalance) == 0):
            self.log(f"Error: {currencyName} not found")
            return 0
        return float(currentBalance[0])


    def buyCurrency(self, currencyPrice: float, buyAmt: float, priceAvg: Dict[str,float], funds: float):
        buyAmt = min(buyAmt, funds)/currencyPrice

        increment = float(self.currencyQuoteInfo[self.currency]['increment'])
        minSize = float(self.currencyQuoteInfo[self.currency]['minSize'])

        if (buyAmt < minSize):
            if (funds > minSize*currencyPrice):
                buyAmt = minSize
            else:
                self.log(f"Buy amount too low at {buyAmt} for {self.currency}. Minimum required is {minSize}")
                return None

        buyAmt = round(round(buyAmt/increment,0)*increment,5)

        time.sleep(self.sleepTime)  # Sleep before call in order to limit calls
        self.authClient.place_market_order(product_id=self.currency+'-USD', side='buy', size=str(buyAmt))

        newAmt = priceAvg['amt'] + buyAmt
        newPrice = ((priceAvg['amt'] * priceAvg['price']) + (buyAmt * currencyPrice))/(priceAvg['amt'] + buyAmt)

        percentChange = (currencyPrice/max(priceAvg['price'],0.00000001)) - 1
        
        self.log(f"Bought {self.currency} -  Amount: {round(buyAmt,3)}  Price: {round(currencyPrice,3)} Cost: {round(currencyPrice*buyAmt,3)} Percent: ({round(percentChange,5)}%)")
        
        priceAvg['amt'] = newAmt
        priceAvg['price'] = newPrice
        
        return priceAvg


    def sellCurrency(self, currencyPrice: float, sellAmt: float, priceAvg: Dict[str,float]):
        if (self.currency not in self.currencyQuoteInfo):
            self.log(f"Currency Quote Info Empty For {self.currency}")
            return None

        if (priceAvg["amt"] == 0):
            print(f"No {self.currency} to sell")
            priceAvg["price"] = currencyPrice
            return priceAvg

        maxSell = self.getBalance(self.currency)
        selling = min(sellAmt/currencyPrice, maxSell, priceAvg['amt'])
        
        increment = float(self.currencyQuoteInfo[self.currency]['increment'])
        minSize = float(self.currencyQuoteInfo[self.currency]['minSize'])

        if (selling < minSize):
            self.log(f"Sell amount too low at {selling} for {self.currency}. Minimum required is {minSize}")
            priceAvg['amt'] = 0
            priceAvg["price"] = currencyPrice
            return priceAvg
        selling = round(round(selling/increment,0)*increment,5)

        time.sleep(self.sleepTime)  # Sleep before call in order to limit calls
        self.authClient.place_market_order(product_id=self.currency+'-USD', side='sell', size=str(selling))

        percentChange = (currencyPrice/max(priceAvg['price'],0.00000001)) - 1
        
        self.log(f"Sold {self.currency} -   Amount: {round(selling,3)}  Price: {round(currencyPrice,3)} Cost: {round(currencyPrice*selling,3)} Percent: ({round(percentChange,5)}%)")

        
        priceAvg['amt'] = max(priceAvg['amt'] - selling, 0)
        if (priceAvg['amt'] < minSize): priceAvg['amt'] = 0
        
        return priceAvg
    
    def getFees(self):
        time.sleep(self.sleepTime)  # Sleep before call in order to limit calls
        return float(self.authClient._send_message('get','/fees')['taker_fee_rate'])

    def getCurrencyPrice(self):
        time.sleep(self.sleepTime)  # Sleep before call in order to limit calls
        return float(self.pubClient.get_product_ticker(product_id=self.currency+'-USD')['price'])
    
    def getQuoteInfo(self, currencies):
        time.sleep(self.sleepTime)  # Sleep before call in order to limit calls
        returnInfo = self.pubClient.get_products()
        for currentCurrency in currencies:
            self.currencyQuoteInfo[currentCurrency] = {}
            currencyQuoteInfo = [x for x in returnInfo if x['id'] == currentCurrency + '-USD']
            if (len(currencyQuoteInfo) > 0):
                self.currencyQuoteInfo[currentCurrency]['minSize'] = currencyQuoteInfo[0]['base_min_size']
                self.currencyQuoteInfo[currentCurrency]['increment'] =  currencyQuoteInfo[0]['base_increment']
    
    def increaseWait(self):
        self.sleepTime += 0.1
        self.sleepTime = max(self.sleepTime, 1)
    



    

        

