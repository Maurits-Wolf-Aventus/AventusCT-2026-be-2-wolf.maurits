def CheckScore(s):
 if s>=60:
  return "Gehaald"
 else:
  return "Oefenen"
n=input("Speler? ")
a=[45,80,60]
t=0
for x in a:
 t=t+x
 print(x,CheckScore(x))
print(n,"Totaal:",t)
