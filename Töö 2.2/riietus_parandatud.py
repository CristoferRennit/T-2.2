# Ilma järgi riietumise soovitused. Parandatud versioon.
nimi = input("Sisesta oma nimi: ").strip()
if not nimi.isalpha(): # parandatud: (:) oli puudu. 
    print("Nimi peab olema ainult tähtedest!")
    nimi = "sõber"
nimi = nimi.capitalize() # parandatud: panin algusesse (nimi =). 

try:
    temp = float(input("Mitu kraadi on õues? ")) # parandatud: int asemel panin float, et saaks ka komakraade sisestada.
except ValueError:
    print("Temperatuur peab olema arv! Võtan 0 kraadi.")
    temp = 0

vihm = input("Kas sajab vihma? (jah/ei) ").strip().lower() # parandatud: panin .lower(), et kui kasutaja kirjutab suurte tähtedega siis programm saak aru.

# Tuule kiiruse kontroll
try:
    tuul = float(input("Kui suur on tuule kiirus (m/s)? "))
except ValueError:
    print("Tuule kiirus peab olema arv! Võtan 0 m/s.")
    tuul = 0

if temp < -10: # parandatud: kontrollime ennem külma temperatuuri, et määrata riietus.
    riided = "talvejope, müts ja kindad"
elif temp < 5:
    riided = "soe jope ja müts"
elif temp < 15: # parandatud: else if oli vale peaks olema elif.
    riided = "kerge jope"
else:
    riided = "T-särk"

if vihm == "jah": # parandatud: oli (=) parandasin (==).
    riided += " ja vihmavari" # parandatud: lisasin + et programm lisaks vihmavarju olemasolevatele riietele.

if tuul > 10:
    riided += " ja tuulekindel jope"

print(f"{nimi}, õues on {temp} kraadi. Pane selga: {riided}.") # parandatud: lisasin "f" et saaks muutujaid kasutada.

if temp >= 25 and vihm != "jah": # parandatud: or asemel panin and et kui üks tingimus ei ole täidetud siis ei anna soovitust.
    print("Ära unusta päikesekreemi!")
elif temp <= -20:
    print("Väga külm! Mõtle, kas pead üldse välja minema.")
