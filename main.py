import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# --- Einstellungen ---
URL = "https://www.digitec.ch/en/s1/product/asus-tuf-gaming-vg257qmr5a-1920-x-1080-pixels-2450-monitor-60882104?offertype=retail&offerid=406802&utm_source=google&utm_medium=cpc&utm_campaign=PROD_CH_PMAX_M5_C3&campaignid=21028347594&adgroupid=&adid=&dgCidg=Cj0KCQjwmunNBhDbARIsAOndKpm1pLB1KEpEXpP4dWq-tZBfUpGzN19JWLq-PWOwsTLB2bLRM2QQf0QaAsapEALw_wcB&gclsrc=aw.ds&gad_source=1&gad_campaignid=21038491582&gbraid=0AAAAADnW3watMOjZoVnz2YZWbBe9bQ0Hq&gclid=Cj0KCQjwmunNBhDbARIsAOndKpm1pLB1KEpEXpP4dWq-tZBfUpGzN19JWLq-PWOwsTLB2bLRM2QQf0QaAsapEALw_wcB"
HISTORY_FILE = "price_history.txt"

def get_current_price():
    options = Options()
    # Die Automatisierung Verstecken
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    try:
        driver.get(URL)
        time.sleep(10) 

        # JavaScript für das man den Preis findet
        js_code = """
            let target = document.body.innerText.match(/CHF\\s?\\d+([.,]\\d+)?/);
            return target ? target[0] : null;
        """
        raw_price = driver.execute_script(js_code)
        
        if raw_price:
            # Nur ziffern lassen
            return int("".join(filter(str.isdigit, raw_price)))
        return None
    finally:
        driver.quit()

def run_monitor():
    print(f"Überprüfe den Preis: {URL}...")
    current_price = get_current_price()
    
    if current_price is None:
        print("Error Preis nicht gefunden")
        return

    # Vorherige Preis lesen
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            lines = f.readlines()
            last_price = int(lines[-1].strip()) if lines else None
    else:
        last_price = None

    # Vergleichen und Bericht
    print("\n" + "="*40)
    print(f"Bericht von Preis")
    print(f"Preis: {current_price} CHF")
    
    if last_price is None:
        print("Es ist die erste Start die Preis ist gespeichert für die Zukünftige vergleiche ")
    elif current_price < last_price:
        difference = last_price - current_price
        print(f"Die Preis ist kleiner sie sparen: {difference} CHF!")
        print(f"War: {last_price} CHF -> Jetzt: {current_price} CHF")
    elif current_price > last_price:
        difference = current_price - last_price
        print(f"Preis ist grösser um {difference} CHF.")
        print(f"War: {last_price} CHF -> Jetzt: {current_price} CHF")
    else:
        print(f"Die Preis ist gleich {current_price} CHF.")
    print("="*40 + "\n")

    # Neue Preis schreiben
    with open(HISTORY_FILE, "w") as f:
        f.write(str(current_price))

if __name__ == "__main__":
    run_monitor()