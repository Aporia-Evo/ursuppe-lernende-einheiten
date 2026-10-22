import requests, time
Q = [
 ("Kashtan Noor Alon 2007", "Varying environments can speed up evolution", "Kashtan"),
 ("Watson Szathmary 2016", "How can evolution learn?", "Szathmary"),
 ("Clune Mouret Lipson 2013", "The evolutionary origins of modularity", "Lipson"),
 ("Hinton Nowlan 1987", "How learning can guide evolution", "Nowlan"),
 ("Ackley Littman 1991", "Interactions between learning and evolution", "Littman"),
 ("Mouret Clune 2015", "Illuminating search spaces by mapping elites", "Clune"),
 ("Mayley 1996", "Landscapes, learning costs, and genetic assimilation", "Mayley"),
]
for lab, title, au in Q:
    for attempt in range(3):
        try:
            r = requests.get("https://api.crossref.org/works", params={"query.bibliographic": title, "query.author": au, "rows": 3}, headers={"User-Agent":"python-requests"}, timeout=30)
            items = r.json()["message"]["items"]
            for it in items[:2]:
                t = (it.get("title") or [""])[0]; y = (it.get("issued",{}).get("date-parts") or [[None]])[0][0]
                ct = (it.get("container-title") or [""])[0]; auth = ", ".join(a.get("family","") for a in it.get("author",[])[:4])
                print(f"{lab} | {t} | {auth} | {y} | {ct} | {it.get('DOI')}")
            break
        except Exception as e:
            time.sleep(4)
    else:
        print(lab, "keine Antwort")
    time.sleep(2)
