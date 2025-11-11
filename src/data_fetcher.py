# src/data_fetcher.py
import requests
from datetime import datetime, timezone

# Endpoint qui donne les marchés récents et actifs
API_URL = "https://gamma-api.polymarket.com/events"

def get_active_markets(limit=10000): #la fonction qui permet de recupérer les marchés actifs.
    try:
        params = {
            "limit": limit,
            "closed": "false",   # Pour filtre les marchés non fermés
            "ascending": "false",
            "Sort by" : "24hr Volume",
            "Frequency" : "All",
            "Status" : "Active"
        }

        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status() #permet de mettre à jour les marchés

        data = response.json() #Pour retourner les données des marchés en format Json(clé: valeur)

        # Pour Gérer automatiquement la liste ou le dictionnaire
        if isinstance(data, list): 
            markets = data
        elif isinstance(data, dict):
            markets = data.get("data") or data.get("markets") or []
        else:
            print("Format inattendu :", type(data))
            markets = []

        print(f"Nombre total de marchés récupérés : {len(markets)}") #Pour afficher le nombre des marchés actifs récupérés

        active_markets = []
        now = datetime.now(timezone.utc)

        for m in markets:
            if not isinstance(m, dict):
                continue

            active = m.get("active", True)
            closed = m.get("closed", False)
            end_date = m.get("end_date_iso") or m.get("end_date")

            if closed or not active:
                continue

            # Vérifier si la date de fin est dans le futur
            if end_date:
                try:
                    end_dt = datetime.fromisoformat(end_date.replace("Z", "+00:00"))
                    if end_dt < now:
                        continue
                except Exception:
                    pass

            active_markets.append(m)

            if len(active_markets) >= limit:
                break

        print(f"Marchés actifs trouvés : {len(active_markets)}")
        return active_markets

    except Exception as e:
        print("Erreur de récupération des marchés :", e)
        return []

if __name__ == "__main__":
    markets = get_active_markets()
    for m in markets:
        print("🎯", m.get("question") or m.get("title"), "→", m.get("end_date"), m.get("description"))
#Possibilité de verifier la description en ajoutant un autre parametre "m.get("description")"