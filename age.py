def age():
    while True:
        try:
            age = int(input("Entrer votre âge : "))

            if age >= 18:
                print("Admis")
            else:
                print("Non Admis")

            break

        except ValueError:
            print("Erreur : Veuillez entrer un nombre entier !")

age()