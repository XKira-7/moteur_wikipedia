import wikipediaapi

search_term = input("entrez la recherche: ")

wiki_wiki = wikipediaapi.Wikipedia(
    user_agent= "MOTEUR/1.0 (Votre_mail@exemple.com)",
    language="fr" )

page = wiki_wiki.page(search_term)

if page.exists():
    print("titre:", page.title)
    print("contenu: ", page.text[:])
    
    
else:
    print("Aucun contenu trouvé ")

