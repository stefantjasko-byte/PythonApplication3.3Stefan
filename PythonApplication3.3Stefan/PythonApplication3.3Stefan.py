print("*** Arvu uurimine ***")
print()
while True: #True tagant : puudu
    try: #Try tagant : puudu
        arv = abs(int(input("Sisesta täisarv => "))) #Pärast kahte koolonit oli kolmandat ka vaja
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0: # nulli ümber jutumärgid mida pole vaja
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0 #Suurima järel tuli 2 võrdusmärki aga vaja ainult 1
    while b > 0:
        number = b % 10 # / peab muutma %
        summa += number # =+ läheb vastupidi +=
        if number > suurim: # < peab muutma >
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa) #summa:" , oli puudu
    print("Suurim number:", suurim)
    print()

    if summa % 3 == 0: #Siit algab lisaülesanne
        print("Arv jagub 3-ga")
    else:
        print("Arv ei jagu 3-ga") #Siit lõppeb
    
        tagurpidi = 0
    b = arv #kirjutasi b = arv juurde
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv: #Oli vaja kahte võrdusmärki
        print("Arv on palindroom") #Palindroomi taga ' aga peab olema "
    else: #Else tagant : puudu
        print("Arv ei ole palindroom")
