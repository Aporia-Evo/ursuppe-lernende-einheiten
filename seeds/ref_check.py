import requests, json
Q = [
 ("Kashtan Alon 2005", "Spontaneous evolution of modularity and network motifs", "Kashtan"),
 ("Kashtan Noor Alon 2007", "Varying environments can speed up evolution", "Kashtan"),
 ("Kouvaris 2017", "How evolution learns to generalise", "Kouvaris"),
 ("Watson Szathmary 2016", "How can evolution learn", "Watson"),
 ("Lande 2009", "Adaptation to an extraordinary environment by evolution of phenotypic plasticity and genetic assimilation", "Lande"),
 ("Clune Mouret Lipson 2013", "The evolutionary origins of modularity", "Clune"),
 ("Lalejini 2021", "evolutionary origins of phenotypic plasticity digital organisms", "Lalejini"),
 ("Ackley Littman 1991", "Interactions between learning and evolution", "Ackley"),
 ("Hinton Nowlan 1987", "How learning can guide evolution", "Hinton"),
 ("Fernando 2018", "Meta-learning by the Baldwin effect", "Fernando"),
 ("Mouret Clune 2015", "Illuminating search spaces by mapping elites", "Mouret"),
 ("Lehman Stanley 2011", "Abandoning objectives: evolution through the search for novelty alone", "Lehman"),
]
for lab, title, au in Q:
    try:
        r = requests.get("https://api.crossref.org/works", params={"query.bibliographic": title, "query.author": au, "rows": 2}, timeout=30).json()
        for it in r["message"]["items"][:1]:
            t = (it.get("title") or [""])[0]; y = (it.get("issued",{}).get("date-parts") or [[None]])[0][0]
            ct = (it.get("container-title") or [""])[0]; auth = ", ".join(a.get("family","") for a in it.get("author",[])[:5])
            print(f"{lab} | {t} | {auth} | {y} | {ct} | {it.get('DOI')}")
    except Exception as e:
        print(lab, "Fehler", e)
