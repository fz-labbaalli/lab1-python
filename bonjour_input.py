question = "Quel est votre prénom ? "
utilisateur = input(question).strip()
total = len(utilisateur)

print("Bonjour", utilisateur, sep=" ")
print("Ravi de te rencontrer, " + utilisateur + " !")
print("Longueur du prénom : " + str(total) + " caractères.")
