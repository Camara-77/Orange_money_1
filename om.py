

def ussd():
    ussd_code = "#144#"
    while True:
        code = input("\nEntrez le code USSD : ")
        if code == ussd_code:
            print("Bienvenue sur Orange Money")
            main_menu()
            break
        else:
            print("Code incorrect, réessayez.")

def main_menu():
    while True:
        print("\n-MENU ORANGE MONEY -")
        print("1. Consulter votre solde")
        print("2. Effectuer un transfert")
        print("3. Achat de crédit")
        print("0. Quitter")

        choix = input("\nVotre choix : ")

        if choix == "1":
            consulter_solde()
        elif choix == "2":
            transfert()
        elif choix == "3":
            achat_credit()
        elif choix == "0":
            quitter()
            break
        else:
            print("Choix invalide. Retour au menu principal.")

def consulter_solde():
    print("\nVotre solde est de : 50 000 FCFA")
    print("0. Retour au menu principal")
    print("9. Quitter")

    while True:
        choix = input("\nVotre choix : ")
        if choix == "0":
            return
        elif choix == "9":
            quitter()
            break
        else:
            print("Choix invalide. Retour au menu principal.")
            return

def transfert():
    print("\nEffectuer un transfert")
    print("Transfert effectué avec succès .")
    print("0. Retour au menu principal")
    print("9. Quitter")

    while True:
        choix = input("\nVotre choix : ")
        if choix == "0":
            return
        elif choix == "9":
            quitter()
            break
        else:
            print("Choix invalide. Retour au menu principal.")
            return

def achat_credit():
    print("\nAchat de crédit")
    print("Vous avez acheter 5000 FCFA .")
    print("0. Retour au menu principal")
    print("9. Quitter")

    while True:
        choix = input("\nVotre choix : ")
        if choix == "0":
            return
        elif choix == "9":
            quitter()
            break
        else:
            print("Choix invalide. Retour au menu principal.")
            return

def quitter():
    print("\nMerci d'avoir utilisé Orange Money Senegal.")

ussd()
