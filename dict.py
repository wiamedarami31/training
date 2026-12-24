etudiant={
    "nom":input("Entrez votre nom :"),
    "age":int(input("Entrez votre age :")),
    "note":int(input("Entrez votre note :"))

}
print("\nInformations de l'étudiant :")
print(etudiant["nom"])
if etudiant["note"]>=10:
    print("Admis")
else:
    print("Non Admis")
print(etudiant)g