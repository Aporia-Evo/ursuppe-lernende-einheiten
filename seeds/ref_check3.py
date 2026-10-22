import requests, time
for lab,title,au in [("Dohare 2024","Loss of plasticity in deep continual learning","Dohare"),("Watson Szathmary 2016","How can evolution learn","Watson"),("Parter 2008","Facilitated variation how evolution learns from past environments","Parter")]:
    for a in range(3):
        try:
            it=requests.get("https://api.crossref.org/works",params={"query.bibliographic":title,"query.author":au,"rows":2},timeout=30).json()["message"]["items"]
            for x in it[:2]:
                print(lab,"|",(x.get("title") or [""])[0],"|",", ".join(y.get("family","") for y in x.get("author",[])[:4]),"|",(x.get("issued",{}).get("date-parts") or [[None]])[0][0],"|",(x.get("container-title") or [""])[0],"|",x.get("DOI"))
            break
        except Exception: time.sleep(4)
    time.sleep(2)
