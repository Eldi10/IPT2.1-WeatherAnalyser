import csv

def csv_einlesen(dateipfad):
    """Liest eine CSV-Datei ein und gibt eine Liste von Dictionaries zurück."""
    daten = []
    try:
        with open(dateipfad, mode='r', encoding='utf-8') as datei:
            reader = csv.DictReader(datei, delimiter=';')
            for zeile in reader:
                daten.append({
                    'datum': zeile.get('datum', ''),
                    'temperatur': float(zeile.get('temperatur', 0)),
                    'windgeschwindigkeit': int(zeile.get('windgeschwindigkeit', 0)),
                    'schneehoehe': int(zeile.get('schneehoehe', 0))
                })
    except FileNotFoundError:
        
        raise FileNotFoundError(f"Datei {dateipfad} nicht gefunden.")
    return daten

def merge(links, rechts, schluessel):
    """Hilfsfunktion für MergeSort zum Zusammenführen."""
    ergebnis = []
    i = j = 0
    while i < len(links) and j < len(rechts):
        if links[i][schluessel] <= rechts[j][schluessel]:
            ergebnis.append(links[i])
            i += 1
        else:
            ergebnis.append(rechts[j])
            j += 1
    ergebnis.extend(links[i:])
    ergebnis.extend(rechts[j:])
    return ergebnis

def merge_sort(liste, schluessel):
    """Rekursiver MergeSort (Teile-und-herrsche)[cite: 26, 48]."""
    if len(liste) <= 1:
        return liste
    mitte = len(liste) // 2
    links = merge_sort(liste[:mitte], schluessel)
    rechts = merge_sort(liste[mitte:], schluessel)
    return merge(links, rechts, schluessel)

def minimum(liste, schluessel):
    """Gibt den Datensatz mit dem kleinsten Wert zurück[cite: 27]."""
    if not liste: return None
    min_ds = liste[0]
    for ds in liste:
        if ds[schluessel] < min_ds[schluessel]:
            min_ds = ds
    return min_ds

def maximum(liste, schluessel):
    """Gibt den Datensatz mit dem grössten Wert zurück[cite: 28]."""
    if not liste: return None
    max_ds = liste[0]
    for ds in liste:
        if ds[schluessel] > max_ds[schluessel]:
            max_ds = ds
    return max_ds

def durchschnitt(liste, schluessel):
    """Berechnet den Mittelwert, gerundet auf 2 Stellen[cite: 29]."""
    if not liste: return None
    werte = [ds[schluessel] for ds in liste]
    return round(sum(werte) / len(werte), 2)

def auswertung(dateipfad):
    """Hauptfunktion für den Terminal-Bericht[cite: 30]."""
    try:
        daten = csv_einlesen(dateipfad)
        if not daten:
            print("Die Datei ist leer.")
            return
        
        # Beispiel: Sortierung nach Temperatur
        sortiert = merge_sort(daten, 'temperatur')
        min_v = minimum(sortiert, 'temperatur')
        max_v = maximum(sortiert, 'temperatur')
        avg_v = durchschnitt(sortiert, 'temperatur')
        
        print(f"Analyse für: {dateipfad}")
        print(f"Min: {min_v['temperatur']} C am {min_v['datum']}")
        print(f"Max: {max_v['temperatur']} C am {max_v['datum']}")
        print(f"Schnitt: {avg_v} C")
    except Exception as e:
        print(f"Fehler: {e}")

if __name__ == "__main__":
    auswertung('wetterdaten.csv')