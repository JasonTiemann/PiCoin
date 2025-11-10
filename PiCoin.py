import cbpro
import time
import json
import sys
import os
import math
import traceback
from BBGUI import GUI
from Logger import Logger
from CoinbaseAPI import CoinbaseAPI
from settings import Settings

# Changeable Variables
priceAvgSaveFile = './priceAvg'
settingsSaveFile = './settings.ini'
settingsObj: Settings = None


# Program
gui = GUI()
logger = Logger("./BBLog.log", [gui.log])

def loadSettings():
    try:
        return Settings(json.loads(open(settingsSaveFile, 'r').read()))
    except Exception as e:
        logger.log("Settings file could not be read.")
        raise Exception(f"Settings file could not be read. {e}")

settingsObj = loadSettings()

cbApi = CoinbaseAPI(settingsObj, logger.log)

logger.log("Initializing")

coinbaseFee = cbApi.getFees() or settingsObj.defaultFee

priceAvg = {}
try:
    priceAvg = json.loads(open(priceAvgSaveFile, 'r').read())
except:
    logger.log("PriceAvg file could not be read")
    raise Exception("PriceAvg file could not be read")

currencies = list(priceAvg.keys())

cbApi.getQuoteInfo(currencies)

for currency in currencies:
    gui.updateHoldPrice(currency,priceAvg[currency]['price'])
    gui.updateAmount(currency,priceAvg[currency]['amt'])

cbApi.setCurrency(currencies[0])


def getMaxBuy():
    worth = priceAvg[cbApi.currency]["amt"] * priceAvg[cbApi.currency]['price']

    step = settingsObj.initialBuyStep if priceAvg[cbApi.currency]["amt"] == 0 else settingsObj.buyStep
    step *= max(math.floor(worth/settingsObj.worthUpperBoundStep),1)
    step = min(step,0.99)

    return priceAvg[cbApi.currency]['price'] * (1-step) * (1-coinbaseFee)

def getMinSell():
    return priceAvg[cbApi.currency]['price'] * (1 + settingsObj.sellStep) * (1 + coinbaseFee)


def setPriceAvg():
    open(priceAvgSaveFile,'w').write(json.dumps(priceAvg))
    # logger.log(f"{cbApi.currency} Updated - AMT: {round(priceAvg[cbApi.currency]['amt'],4)} Price:{round(priceAvg[cbApi.currency]['price'],4)}")
    gui.updateAmount(cbApi.currency, priceAvg[cbApi.currency]['amt'])
    gui.updateHoldPrice(cbApi.currency, priceAvg[cbApi.currency]['price'])


selectedCurrency = 0
while True:
    try:
        currentTime = time.time()
        if (currentTime > settingsObj.lastUpdated + settingsObj.settingsUpdateRate):
            settingsObj = loadSettings()
        currencyPrice = cbApi.getCurrencyPrice()
        gui.updateCurrPrice(cbApi.currency, currencyPrice)
        
        percentChange = (currencyPrice/max(priceAvg[cbApi.currency]['price'],0.00000001)) - 1

        funds = cbApi.getBalance("USD")
        gui.updateAmount("USD",funds)

        # Buy Check
        if (currencyPrice < getMaxBuy() and funds > 0.1):
                buyPrice = currencyPrice * (1 - coinbaseFee)
                buyStep = settingsObj.initialBuyStep if priceAvg[cbApi.currency]["amt"] == 0 else settingsObj.buyStep
                multiplier = max(abs(percentChange)/(((1+buyStep)*(1+coinbaseFee))-1),1)
                buyAmt = settingsObj.initialBuyAmt if priceAvg[cbApi.currency]["amt"] == 0 else settingsObj.buySellAmt
                
                response = cbApi.buyCurrency(currencyPrice, multiplier * buyAmt, priceAvg[cbApi.currency], funds)
                if (response != None):
                    priceAvg[cbApi.currency] = response
                    setPriceAvg()

        # Sell Check
        elif (currencyPrice > getMinSell()):
            multiplier = max(abs(percentChange)/(((1+settingsObj.sellStep)*(1+coinbaseFee))-1),1)

            response = cbApi.sellCurrency(currencyPrice, multiplier * settingsObj.buySellAmt, priceAvg[cbApi.currency])
            gui.updateAmount("USD", cbApi.getBalance("USD"))
            if (response != None):
                priceAvg[cbApi.currency] = response
                setPriceAvg()


        # Update Amount
        newAmt = cbApi.getBalance(cbApi.currency)
        if (newAmt != priceAvg[cbApi.currency]["amt"]):
            priceAvg[cbApi.currency]["amt"] = newAmt
            setPriceAvg()


        selectedCurrency = (selectedCurrency + 1) % len(currencies)
        cbApi.setCurrency(currencies[selectedCurrency])
        
    except KeyboardInterrupt:
        logger.log("Session ended by user")
        logger.close()
        break
    except Exception as e:
        try:
            logger.log(f"There was an error: {traceback.format_exc()}")
        except:
            print(f"Logging issue")
            print(traceback.format_exc())
        time.sleep(15)
        cbApi.increaseWait()


logger.log("PiCoin quit unexpectedly.")


