import requests
import json

class GUI:
    baseUrl = "http://picoin.jasonthedev.com/API/"

    def log(self, message:str):
        response = requests.post(self.baseUrl+"Log/", {"message":message}).text.strip()
        if (response != "Success"):
            print("GUI Error: " + response)

    def updateCurrPrice(self, currency: str, currPrice: float):
        response = requests.post(self.baseUrl+"CurrPrice/", {"currency":currency, "currPrice":currPrice}).text.strip()
        if (response != "Success"):
            print("GUI Error: " + response)

    def updateAmount(self, currency: str, amount: float):
        response = requests.post(self.baseUrl+"Amount/", {"currency":currency, "amount":amount}).text.strip()
        if (response != "Success"):
            print("GUI Error: " + response)

    def updateHoldPrice(self, currency: str, holdPrice: float):
        response = requests.post(self.baseUrl+"HoldPrice/", {"currency":currency, "holdPrice":holdPrice}).text.strip()
        if (response != "Success"):
            print("GUI Error: " + response)