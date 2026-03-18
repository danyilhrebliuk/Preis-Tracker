# Price Monitor (Python & Selenium)

Ein automatisiertes Tool zur Überwachung von Produktepreisen.

## Ziel des Projekts
Ich habe dieses Tool entwickelt um Preisänderungen für spezifische Hardware (z.B. Monitore) zu verfolgen. Das Programm erkennt, ob ein Produkt günstiger oder teurer geworden ist und gibt einen entsprechenden Bericht aus.

## Funktionen
- **Web Scraping:** Nutzt Selenium, um dynamische Inhalte zu lesen.
- **Bot-Detection Bypass:** Verwendet spezielle Browser-Optionen, um nicht blockiert zu werden.
- **Datenvergleich:** Speichert den letzten Preis in einer lokalen Datei (`price_history.txt`) und vergleicht ihn beim nächsten Start mit dem aktuellen Preis.

## Installation & Ausführung
1. Repository klonen.
2. Bibliotheken installieren: `pip install selenium webdriver-manager`.
3. Skript ausführen: `python main.py`.

## Warum dieses Projekt für meine Lehre relevant ist
Es zeigt mein Verständnis für:
- Automatisierung von Prozessen.
- Logik und Datenmanagement (Vergleich von Alt- und Neudaten).
- Fehlerbehandlung (Exception Handling).
