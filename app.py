from pypresence import Presence
import time

# Mettez ici votre ID d'application Discord
client_id = "1566425501143138384" 

RPC = Presence(client_id)
RPC.connect()

print("Rich Presence activé avec succès !")

# Définition du statut
while True:
    RPC.update(
        details="Exploring the forest",
        state="On an adventure",
        start=int(time.time()) # Pour afficher le chronomètre (horodatage)
    )
    time.sleep(15)