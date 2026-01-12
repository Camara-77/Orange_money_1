# Simulation USSD Orange Money 
# Code : #144#

solde = 50000  # solde initial
code_secret = "1234"

def ussd():
    ussd_code = "#144#"
    while True:
        code = input("Entrez le code USSD : ")
        if code == ussd_code:
            print("\nBienvenue sur Orange Money\n")
            main_menu()
            break
        else:
            print("Code incorrect, réessayez.\n")


def verifier_code_secret():
    tentatives = 3
    while tentatives > 0:
        code = input("Entrez votre code secret : ")
        if code == code_secret:
            return True
        else:
            tentatives -= 1
            print(f"Code incorrect. Tentatives restantes : {tentatives}")
    print("Trop de tentatives. Opération annulée.")
    return False


def consulter_solde():
    print(f"\nVotre solde est de : {solde} FCFA")
    retour_menu()


def effectuer_transfert():
    global solde

    while True:
        numero = input("Entrez le numéro du bénéficiaire : ")
        if numero.isdigit() and len(numero) == 9 and  numero[0] == "7" and numero[1] in ["6", "7", "5", "1", "8", "0", "2", "3", "4", "9"]:
            break
        else:
            print("Numéro invalide, réessayez.")

    while True:
        montant_str = input("Entrez le montant du transfert : ")
        if montant_str.isdigit():
            montant = int(montant_str)
            if montant <= 0:
                print("Le montant doit être supérieur à 0.")
            elif montant > solde:
                print("Solde insuffisant.")
            else:
                break
        else:
            print("Montant invalide, réessayez.")

    if verifier_code_secret():
        solde -= montant
        print(f"\nFélicitations ! Vous avez transféré {montant} FCFA à {numero}.")
    else:
        print("Transfert annulé.")

    retour_menu()


def achat_credit_w():
    global solde
    while True:
        montant_str = input("Entrez le montant de crédit à acheter : ")
        if montant_str.isdigit():
            montant = int(montant_str)
            if montant <= 0:
                print("Le montant doit être supérieur à 0.")
            elif montant > solde:
                print("Solde insuffisant.")
            else:
                break
        else:
            print("Montant invalide, réessayez.")

    if verifier_code_secret():
        solde -= montant
        print(f"\nVous avez acheté {montant} FCFA de crédit avec succès.")
    else:
        print("Achat annulé.")

    retour_menu()


def retour_menu():
    print("\n0. Menu principal")
    print("9. Quitter")
    choix = input("Votre choix : ")
    if choix == "0":
        main_menu()
    elif choix == "9":
        quitter()
    else:
        print("Choix incorrect.")
        retour_menu()


def quitter():
    print("\nMerci d'avoir utilisé Orange Money. À bientôt !")


def main_menu():
    while True:
        print("\n===== MENU ORANGE MONEY =====")
        print("1. Consulter votre solde")
        print("2. Effectuer un transfert")
        print("3. Achat de crédit")
        print("9. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            consulter_solde()
            break
        elif choix == "2":
            effectuer_transfert()
            break
        elif choix == "3":
            achat_credit()
            break
        elif choix == "9":
            quitter()
            break
        else:
            print("Choix incorrect, réessayez.")


ussd()
