print("Salam.Bu menim ilk calismamdir.Nese sehvlik olsa coxda aldiris etmeyin.Buyurun nese sualiniz olsa verin cavablandirmaga calisacam.Ilk sualla baslayag")
print()
ad=input("Adin nedir?   ")
print()
print("Salam. " + ad + " xos geldin ")
try:
  yas = int(input("Yasin necedir  "))
  if yas >=18:
    print()
    print("sen boyuksen")
  else:
    print()
    print("sen usaqsan")
except ValueError:
  print()
  print("Yasini ancaq reqemlerle yaz ")  
  while True:
    try:
        yas = int(input("Yasin necedir? "))
        break
    except ValueError:
        print("Yasini ancaq reqemlerle yaz")

print("Yaxsi, basa dusdum. Sen " + str(yas) + " yasindasan.")

if yas >= 18:
    print("sen boyuksen")
else:
    print("sen usaqsan")
