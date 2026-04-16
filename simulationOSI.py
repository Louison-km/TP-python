# SIMULATION DU MODELE OSI EN PYTHON

# ENCAPSULATION 

def application(data):
    print("\n[Application]")
    print("Rôle : Interface avec l'utilisateur")
    print("Donnée :", data)
    return "APP[" + data + "]"

def presentation(data):
    print("\n[Présentation]")
    print("Rôle : Encodage / chiffrement")
    print("Transformation : ajout PRE[]")
    return "PRE[" + data + "]"

def session(data):
    print("\n[Session]")
    print("Rôle : Gestion de la communication")
    print("Transformation : ajout SES[]")
    return "SES[" + data + "]"

def transport(data):
    print("\n[Transport]")
    print("Rôle : Transmission fiable (TCP)")
    print("Transformation : ajout TRA[] (port)")
    return "TRA[" + data + "]"

def reseau(data):
    print("\n[Réseau]")
    print("Rôle : Routage (IP)")
    print("Transformation : ajout RES[] (adresse IP)")
    return "RES[" + data + "]"

def liaison(data):
    print("\n[Liaison de données]")
    print("Rôle : Transmission locale (MAC)")
    print("Transformation : ajout LIA[] (adresse MAC)")
    return "LIA[" + data + "]"

def physique(data):
    print("\n[Physique]")
    print("Rôle : Transmission électrique / binaire")
    print("Transformation : ajout PHY[] (bits)")
    return "PHY[" + data + "]"


# DECAPSULATION 

def de_physique(data):
    print("\n[Décapsulation Physique]")
    print("Suppression de PHY")
    return data.replace("PHY[", "").rstrip("]")

def de_liaison(data):
    print("\n[Décapsulation Liaison]")
    print("Suppression de LIA")
    return data.replace("LIA[", "").rstrip("]")

def de_reseau(data):
    print("\n[Décapsulation Réseau]")
    print("Suppression de RES")
    return data.replace("RES[", "").rstrip("]")

def de_transport(data):
    print("\n[Décapsulation Transport]")
    print("Suppression de TRA")
    return data.replace("TRA[", "").rstrip("]")

def de_session(data):
    print("\n[Décapsulation Session]")
    print("Suppression de SES")
    return data.replace("SES[", "").rstrip("]")

def de_presentation(data):
    print("\n[Décapsulation Présentation]")
    print("Suppression de PRE")
    return data.replace("PRE[", "").rstrip("]")

def de_application(data):
    print("\n[Décapsulation Application]")
    print("Suppression de APP")
    return data.replace("APP[", "").rstrip("]")


#  PROGRAMME PRINCIPAL

print("===================================")
print("   SIMULATION DU MODELE OSI")
print("===================================")

message = input("\nEntrez votre message : ")

print("\n========== ENCAPSULATION ==========")

data = application(message)
data = presentation(data)
data = session(data)
data = transport(data)
data = reseau(data)
data = liaison(data)
data = physique(data)

print("\nMessage final envoyé :", data)

print("\n========== DECAPSULATION ==========")

data = de_physique(data)
data = de_liaison(data)
data = de_reseau(data)
data = de_transport(data)
data = de_session(data)
data = de_presentation(data)
data = de_application(data)

print("\nMessage reçu :", data)

print("\n===================================")
print("   FIN DE LA SIMULATION")
print("===================================")