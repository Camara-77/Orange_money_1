liste_app=[]
def elimination_maj():
    texte = texte.strip()
    if texte:
        return texte[0].upper() + texte[1: ].lower()
    return texte
def ajout_aprenant():
    while True:
        nom = input ("Entrer le nom de l'eleve: ")
        if nom.isalpha():
            break
        else:
            print(f"information incorrecte reessayer: ")


    while True:
        prenom = input(f"entrer le prenom de l'eleve: ")
        if prenom.isalpha():
            
            break
        else:
            print(f"information incorrecte reesseyez: ")  
        
    while True:
        promotion =  input(f"entrer la promotion: ")
        if promotion.isdigit():
            if 1 <= promo  <= 1000:
                promotion = "p" + str(promo)
            break
        else:
            print(f"information incorrecte reesseyez: ")

    identifiant= len(liste_app)+1

    apprenant ={
        "nom":nom,
        "prenom":prenom,
        "promotion": promotion,
        "id": identifiant,
        "status": "absent"
    }

    liste_app.append(apprenant)

def marquer_present():
    if not liste_app:
        print("aucun enregistrement")
        return

    print('------marquer present-----')
    for eleve in liste_app:
        print(f"aprenant: {eleve["prenom"]} {eleve["nom"]} {eleve["id"]} ")
        while True:
            status = input(f"marquer present ou absent: ")
            if status in ["present","absent"]:
                eleve["status"] = status
                break
            else:
                print(f"information incorrecte reesseyez: ") 


def affiche_apprenant():
    for i in liste_app:
        print(f"{i ["id"]} :  {i ["nom"]}  {i ["prenom"]}  {i ["promotion"]}  {i ["status"]}")



def taux_presence():
    cpt=0
    for i in liste_app:
        if i["status"] == "present":
            cpt +=1
    taux = cpt * 100/ len(liste_app)
    print(f"le taux de presence est egale a : {taux} %")

def liste_des_presents():
    for i in liste_app:
        #print(i)
        if i["status"] == "present" :
            print(f"{i["nom"]} { i ["prenom"]} { i ["id"]}")


         

# boucle principale

while True:
    print("\nMENU")
    print("1. Ajout_aprenant")
    print("2. les status")
    print("3. les apprenant")
    print("4. taux de presence")
    print("5. liste des presents")
    print("6. Quitter")
    choix = input("\n Votre choix")

    if choix == "1":
        ajout_aprenant()
    elif choix == "2":
        marquer_present()
    elif choix == "3":
        affiche_apprenant()
    elif choix == "4":
        taux_presence()
    elif choix == "5":
        liste_des_presents()
    elif choix == "6":
        print ("bye")
    break
else:
    print( "Choix incorrecte veuiller reesseyer")
while True:
    nom = input ("Entrer le nom de l'eleve: ")
    if nom.isalpha():
        break
    else:
        print(f"information incorrecte reessayer: ")


while True:
    prenom = input(f"entrer le prenom de l'eleve: ")
    if prenom.isalpha():
        
        break
    else:
        print(f"information incorrecte reesseyez: ")  
    
while True:
    promotion =  input(f"entrer la promotion: ")
    if promotion.isdigit():
        if 1 <= promo  <= 1000:
            promotion = "p" + str(promo)
        break
    else:
        print(f"information incorrecte reesseyez: ")

identifiant= len(liste_app)+1

apprenant ={
    "nom":nom,
    "prenom":prenom,
    "promotion": promotion,
    "id": identifiant,
    "status": "absent"
}

liste_app.append(apprenant)

def marquer_present():
    if not liste_app:
        print("aucun enregistrement")
        return

print('------marquer present-----')
for eleve in liste_app:
    print(f"aprenant: {eleve["prenom"]} {eleve["nom"]} {eleve["id"]} ")
    while True:
        status = input(f"marquer present ou absent: ")
        if status in ["present","absent"]:
            eleve["status"] = status
            break
        else:
            print(f"information incorrecte reesseyez: ") 


def affiche_apprenant():
    for i in liste_app:
        print(f"{i ["id"]} :  {i ["nom"]}  {i ["prenom"]}  {i ["promotion"]}  {i ["status"]}")



def taux_presence():
        cpt=0
for i in liste_app:
    if i["status"] == "present":
        cpt +=1
taux = cpt * 100/ len(liste_app)
print(f"le taux de presence est egale a : {taux} %")

def liste_des_presents():
    for i in liste_app:
    #print(i)
     if i["status"] == "present" :
        print(f"{i["nom"]} { i ["prenom"]} { i ["id"]}")


        

# boucle principale

while True:
    print("\nMENU")
    print("1. Ajout_aprenant")
    print("2. les status")
    print("3. les apprenant")
    print("4. taux de presence")
    print("5. liste des presents")
    print("6. Quitter")
    choix = input("\n Votre choix")

if choix == "1":
        ajout_aprenant()
elif choix == "2":
        marquer_present()
elif choix == "3":
        affiche_apprenant()
elif choix == "4":
        taux_presence()
elif choix == "5":
        liste_des_presents()
elif choix == "6":
        print ("bye")
        break
else:
        print( "Choix incorrecte veuiller reesseyer")