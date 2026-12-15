

print("=== KROONOS-9: KOSMOSEJAAM ===")

nimi = input("Mis on sinu nimi? ")

if nimi == "":
    nimi = "Nimetu"

print()
print("Alarm huilgab ja tuled vilguvad punaselt.")
print("Kosmosejaamas on keegi veel...")
print(nimi + ", kuhu sa lähed?")

print("1 - Meditsiiniosakonda")
print("2 - Tehnikaosakonda")
print("3 - Peidan end kajutisse")

koht = input("Sinu valik (1/2/3): ")

# ---------- KOHA VALIMINE ----------

if koht == "3":

    print()
    print("Sa lukustad end kajutisse.")
    print("Keegi koputab vaikselt uksele...")
    print("Sa ei ava ust.")
    print("Jaamast saab hapnik otsa.")

    print("LÕPP 1: VAIKUS")

elif koht == "1":

    print()
    print("Meditsiiniosakond on tühi.")
    print("Laual lebab kaks eset:")
    print("a - Rahustiga süstal")
    print("b - Ere taskulamp")

    ese = input("Mida sa kaasa võtad (a/b): ")

    if ese == "a":
        print("Sa võtad rahustiga süstla.")
    elif ese == "b":
        print("Sa võtad taskulambi.")
    else:
        print("Valisid tundmatu eseme.")

    print()
    print("VENTILATSIOONIST ROOMAB VÄLJA MIDAGI HIRMSAT!")
    print("Kuhu sa põgened?")
    print("1 - Päästekapsli juurde")
    print("2 - Juhtimisruumi")

    tee = input("Sinu valik (1/2): ")

    if tee == "1":
        print("Sa jõuad päästekapslini ja käivitad selle.")
        print("Sa oled elus!")
        print("LÕPP 2: PÕGENEMINE")

    elif tee == "2":
        print("Sa saadad kosmosesse hädasignaali.")
        print("Uks hakkab purunema.")
        print("Päästjad saavad teada tõe, kuid sina ei jää ellu.")
        print("LÕPP 3: VIIMANE SIGNAAL")

    else:
        print("Vale valik!")

elif koht == "2":

    print()
    print("Tehnikaosakonnas undavad torud.")
    print("Põrandal lebab kaks eset:")
    print("a - Plasmalõikur")
    print("b - Tulekustuti")

    ese = input("Mida sa kaasa võtad (a/b): ")

    if ese == "a":
        print("Sa võtad plasmalõikuri.")
    elif ese == "b":
        print("Sa võtad tulekustuti.")
    else:
        print("Valisid tundmatu eseme.")

    print()
    print("VENTILATSIOONIST ROOMAB VÄLJA MIDAGI HIRMSAT!")
    print("Kuhu sa põgened?")
    print("1 - Päästekapsli juurde")
    print("2 - Juhtimisruumi")

    tee = input("Sinu valik (1/2): ")

    if tee == "1":
        print("Sa jõuad päästekapslini ja käivitad selle.")
        print("Sa oled elus!")
        print("LÕPP 2: PÕGENEMINE")

    elif tee == "2":
        print("Sa saadad kosmosesse hädasignaali.")
        print("Uks hakkab purunema.")
        print("Päästjad saavad teada tõe, kuid sina ei jää ellu.")
        print("LÕPP 3: VIIMANE SIGNAAL")

    else:
        print("Vale valik!")

else:
    print("Sellist valikut ei ole!")

print()
print("MÄNG ON LÄBI!")
