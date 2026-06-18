import csv
from scipy.stats import pearsonr
# algorithme de reconnaissance de signaux associé à mon experience 1

# Chargement des signaux depuis les fichiers CSV 

bleuref = []
with open("b10.csv", newline="", encoding="utf-8") as csvfile:
    reader = csv.reader(csvfile, delimiter=',') 
    next(reader)
    next(reader)
    for row in reader:
        if len(row) > 1 and row[1] != "":  
            bleuref.append(float(row[1]))

roseref = []
with open("r10.csv", newline="", encoding="utf-8") as csvfile:
    reader = csv.reader(csvfile, delimiter=',') 
    next(reader)
    next(reader)
    for row in reader:
        if len(row) > 1 and row[1] != "":  
            roseref.append(float(row[1]))

test = []
with open("b20.csv", newline="", encoding="utf-8") as csvfile:
    reader = csv.reader(csvfile, delimiter=',') 
    next(reader)
    next(reader)
    for row in reader:
        if len(row) > 1 and row[1] != "":  
            test.append(float(row[1]))


#  Corrélation de Pearson (formule présente sur le diaporama)  
def pearson_correlation(signal_test, signal_ref):
    
    rho, _ = pearsonr(signal_test, signal_ref)
    
    return rho


# Calcul des scores
score_bleuref = pearson_correlation(test, bleuref)
score_roseref = pearson_correlation(test, roseref)


# Résultats obtenus
print("Corrélation Pearson avec référence bleu :", round(score_bleuref, 2))
print("Corrélation Pearson avec référence rose :", round(score_roseref, 2))


dico = {
    'bleu': score_bleuref,
    'rose': score_roseref
}


meilleure_couleur = max(dico, key=dico.get)


print()  
print("Le signal test correspond le mieux à la référence :", meilleure_couleur, "(Score :", round(dico[meilleure_couleur], 2), ")")