print("Salam. Bu menim ilk calismamdir. Nese sehvlik olsa coxda aldiris etmeyin.")
print("Buyurun, nese sualiniz olsa verin, cavablandirmaga calisacam. Ilk sualla baslayaq.")
print()

ad = input("Adin nedir? ")
print()
print("Salam, " + ad + ", xos geldin!")
print()

while True:
    try:
        yas = int(input("Yasin necedir? "))
        break
    except ValueError:
        print()
        print("Yasini ancaq reqemlerle yaz")

print()
print("Yaxsi, basa dusdum. Sen " + str(yas) + " yasindasan.")

if yas >= 18:
    print("Sen boyuksen")
else:
    print("Sen usaqsan")
