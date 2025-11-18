#!/usr/bin/env python3

import sys

def pluriel(mots):
   
#---------------------------------------------------
#                      PRÉAMBULE
#---------------------------------------------------

    terminaison = {
        'z':'',
        's':'',
        'x':'',
        'al':'aux',
        'au':'aux',
        'eu':'eux',
        #'ou' et'ail' inutile car pluriel standard en -s
    }
    casParticuliers = {
            'oeil':'yeux',
            'monsieur':'messieurs',
            'madame':'mesdames',
            'pneu':'pneus',
            'landau':'landaus',
            'bleu':'bleus',
            'festival':'festivals',
            'chacal':'chacals',
            'bal':'bals',
            'carnaval':'carnavals',
            'récital':'récitals',
            'corail':'coraux',
            'travail':'travaux',
            'vitrail':'vitraux',
            'bail':'baux',
            'bijou':'bijoux',
            'chou':'choux',
            'genou':'genoux',
            'caillou':'cailloux',
            'hibou':'hiboux',
            'joujou':'joujoux',
            'pou':'poux'
        }
    
    résultat =[] #on initialise la liste de mots à retourner

#--------------------------------------------------------
#                         SCRIPT
#--------------------------------------------------------

    for mot in mots:
        
    #PROBLÈME : les dictionnaires sont sensibles à la casse mais on a pas envie d'avoir plusieurs dictionnaires, il vaut mieux travailler directement avec les chaînes de caractères
       
        motOriginal = mot #on récupère la casse originale du mot
        mot = mot.lower() #on transforme le mot en minuscule
        
    #on check quelle terminaison prendre :
    
        if mot in casParticuliers : # cas particuliers
            
            if motOriginal.islower() : #si casse originale minuscule
                résultat.append(casParticuliers[mot])
            
            elif motOriginal.isupper() : #si casse originale majuscule
                résultat.append(casParticuliers[mot].upper())
            
            else : #si casse originale en 'nom propre'
                résultat.append(casParticuliers[mot].capitalize())
            
        elif mot[-1::] in terminaison: #cas en s, x et z
            
            if motOriginal.islower() :
                résultat.append(mot)
            
            elif motOriginal.isupper() :
                résultat.append(mot.upper())
            
            else :
                résultat.append(mot.capitalize())
        
        elif mot[-2::] in terminaison: #cas en al, au et eu
            
            concat = mot[:-2:]+terminaison[mot[-2::]]
            
            if motOriginal.islower() :
                résultat.append(concat) #'al', 'au', 'eu'
            
            elif motOriginal.isupper() :
                résultat.append(concat.upper())
                
            else :
                résultat.append(concat.capitalize())
                
        else : #cas classiques (ajout -s en fin de mot)
            
            concat = mot+'s'
            
            if motOriginal.islower() :
                résultat.append(concat)
            
            elif motOriginal.isupper() :
                résultat.append(concat.upper())
                
            else :
                résultat.append(concat.capitalize())
                
    
    #on retourne la liste des mots mis au pluriel
    return résultat[1::] #on évite l'élément 0 pluriel.py
    
print(pluriel(sys.argv))
