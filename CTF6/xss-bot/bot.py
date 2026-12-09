import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
CIBLE = os.environ.get("CIBLE", "http://xss-web:5000")
FLAG = os.environ["FLAG"]
INTERVALLE = int(os.environ.get("INTERVALLE", "15")) # secondes entre deux visites
def visiter():
 options = Options()
 options.binary_location = "/usr/bin/chromium"
 for argument in ("--headless=new", "--no-sandbox", "--disable-dev-shm-usage", "--disablegpu"):
 options.add_argument(argument)
 navigateur = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=options)
 try:
 navigateur.set_page_load_timeout(10)
 # Il faut avoir chargé une page du domaine avant de pouvoir y poser un cookie
 navigateur.get(CIBLE + "/ping")
 navigateur.add_cookie({"name": "flag", "value": FLAG, "path": "/"})
 navigateur.get(CIBLE + "/")
 time.sleep(3) # laisse le temps au script injecté de s'exécuter
 finally:
 navigateur.quit()
if __name__ == "__main__":
 print("Bot administrateur démarré", flush=True)
 while True:
 try:
 visiter()
 print("Visite effectuée", flush=True)
 except Exception as erreur: # le site peut ne pas être encore disponible
 print(f"Visite impossible : {erreur}", flush=True)
 time.sleep(INTERVALLE)
