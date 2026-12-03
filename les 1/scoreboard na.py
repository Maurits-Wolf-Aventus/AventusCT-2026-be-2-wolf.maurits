GRENS = 60


def check_score(score):
    # Vanaf 60 punten is de score gehaald.
    if score >= GRENS:
        return "Gehaald"
    else:
        return "Oefenen"


speler = input("Speler? ")
scores = [45, 80, 60]
totaal = 0

for score in scores:
    totaal = totaal + score
    print(score, check_score(score))

print(speler, "Totaal:", totaal)
