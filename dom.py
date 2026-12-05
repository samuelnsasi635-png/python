import unicodedata


nom = input("Entrez votre nom : ")
voyelles = "aeiouy"
voyelles_trouvees = []

for position, caractere in enumerate(nom, start=1):
    lettre_sans_accent = unicodedata.normalize("NFD", caractere.lower())[0]
    if lettre_sans_accent in voyelles:
        voyelles_trouvees.append((caractere, position))

print(f"Nombre de voyelles : {len(voyelles_trouvees)}")

if voyelles_trouvees:
    print("Voyelles et positions :")
    for voyelle, position in voyelles_trouvees:
        print(f"- {voyelle} : position {position}")
else:
    print("Aucune voyelle trouvée.")




