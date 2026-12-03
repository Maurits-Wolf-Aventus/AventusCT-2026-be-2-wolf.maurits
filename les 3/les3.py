import datetime
import locale

locale.setlocale(locale.LC_TIME, "nl_NL")

nu = datetime.datetime.now()

print(nu.strftime("%Y-%m-%d %H:%M:%S"))

jaar = int(input("geboortejaar: "))
maand = int(input("geboortemaand: "))
dag = int(input("geboortedag: "))

geboorte = datetime.datetime(jaar, maand, dag)

print("jaar:", geboorte.year)
print("maand:", geboorte.month)
print("dag:", geboorte.day)

print(nu.strftime("%A").capitalize(), nu.day, nu.strftime("%B").capitalize(), nu.year)

dag2 = int(input("dag: "))
maand2 = int(input("maand: "))
jaar2 = int(input("jaar: "))

datum = datetime.datetime(jaar2, maand2, dag2)
verschil = datum - nu

print("dagen verschil:", verschil.days)

geboorte_dag = int(input("verjaardag dag: "))
geboorte_maand = int(input("verjaardag maand: "))

vandaag = datetime.datetime.today()
verjaardag = datetime.datetime(vandaag.year, geboorte_maand, geboorte_dag)

if verjaardag < vandaag:
    verjaardag = datetime.datetime(vandaag.year + 1, geboorte_maand, geboorte_dag)

dagen_te_gaan = (verjaardag - vandaag).days

print("je verjaardag is over", dagen_te_gaan, "dagen")
print("dat is op een", verjaardag.strftime("%A").capitalize())
