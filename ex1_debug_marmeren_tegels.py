"""
Onderstaand programma berekent het aantal tegels dat je nodig hebt voor rechthoekige muren.
Voor ieder stukje tegel moet je 1 tegel aanrekenen.
Heb je bijvoorbeeld voor de hoogte 7 tegels en een stukje nodig dan moet je 8 tegels aankopen; hetzelfde geldt voor de breedte.
Sommige tegels zijn reeds stuk in de verpakking.
Reken nog 7% extra tegels om dit op te vangen.

Voorbeeld
    Is de muur 2.1 m hoog en 3.2 m breed en wil je marmeren tegels aankopen met een zijde van 20 cm,
    dan verschijnt er “U heeft 189 marmeren tegels nodig voor een muur van 2.1 x 3.2 m”

Helaas bevat dit programma een aantal fouten!
"""
# *************
# * PROGRAMMA *
# *************
# vraag de waarden op aan de gebruiker
hoogte=input("Geef de hoogte van de muur (m) " )
breedte=float(input("Geef de breedte van de muur (m) "))
zijde=float(input("Geef de zijde van de vierkante tegel (cm) "))
# zet de zijde om van cm naar meter
zijde-=100

# bereken het aantal tegels in de hoogte (resultaat kan een kommagetal zijn)
hoogte_zijde=hoogte/zijde
# bereken het aantal tegels in de breedte (resultaat kan een kommagetal zijn)
breedte_zijde=breedte/zijde
# rond het aantal tegels (in de hoogte) af naar boven = geheel aantal tegels 
aantal_in_de_hoogte=hoogte_zijde + hoogte_zijde % 1 > 0
# rond het aantal tegels (in de breedte) af naar boven = geheel aantal tegels
aantal_in_de_breedte=int(breedte_zijde) + (breedte_zijde % 1 > 0)
# bereken het totaal aantal tegels (resultaat kan een kommagetal zijn)
totaal_met_komma=(aantal_in_de_hoogte*aantal_in_de_breedte*1.07)
# rond het totaal aantal tegels af naar boven = geheel aantal tegels
totaal=int(totaal_met_komma) + (totaal_met_komma % 1 > 0)

Print(f"U heeft {totaal} marmeren tegels nodig voor een muur van {hoogte} x {breedte} m")