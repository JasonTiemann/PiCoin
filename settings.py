from typing import Dict
import time

class Settings:
    coinbaseKey: str = ""
    coinbasePass: str = ""
    coinbaseSecret: str = ""
    buySellAmt: float = 0.0
    initialBuyAmt: float = 0.0
    initialBuyStep: float = 0.0
    buyStep: float = 0.0
    sellStep: float = 0.0
    defaultFee: float = 0.0

    settingsUpdateRate: float = 30.0
    lastUpdated: float = 0.0
    worthUpperBoundStep: float = 100.0

    requiredSettings = ["coinbaseKey","coinbasePass","coinbaseSecret","buySellAmt","initialBuyAmt","initialBuyStep","buyStep","sellStep","defaultFee"]

    def __init__(self, settingsDict: Dict[str,object]):
        for requirement in self.requiredSettings:
            if (requirement not in settingsDict):
                raise Exception(f"Settings Error: Missing setting {requirement}")

        # Required Settings
        self.coinbaseKey = settingsDict["coinbaseKey"]
        self.coinbasePass = settingsDict["coinbasePass"]
        self.coinbaseSecret = settingsDict["coinbaseSecret"]
        self.buySellAmt = settingsDict["buySellAmt"]
        self.initialBuyAmt = settingsDict["initialBuyAmt"]
        self.initialBuyStep = settingsDict["initialBuyStep"]
        self.buyStep = settingsDict["buyStep"]
        self.sellStep = settingsDict["sellStep"]
        self.defaultFee = settingsDict["defaultFee"]

        # Optional Settings
        if ("settingsUpdateRate" in settingsDict):
            self.settingsUpdateRate = settingsDict["settingsUpdateRate"]

        if ("worthUpperBoundStep" in settingsDict):
            self.worthUpperBoundStep = settingsDict["worthUpperBoundStep"]

        self.lastUpdated = time.time()
        