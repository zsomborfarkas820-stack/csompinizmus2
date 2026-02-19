print("------Autó szerelő szimulátor-----")
print("Szervized van")
print("Vásárló bejön")
print("Megkérdezi ki e cseréled az olajat") 
ember = 3
te = 3
while ember > 0 and te > 0:
    en = input("mit válaszolsz?:")
    
    if en == "nem":
        print("elvesztettél egy vevőt!")
        ember -= 1
        
    elif en == "igen" :
        print("Szereztél egy vevőt!")
    te -= 1
    
    print("Megvan a lehetőség, hogy terjeszkedj")
    en = input ("Terjeszkedsz?")
    if en == "nem" :
        print("csődbe mentél!")
        break

    elif en == "miért is ne" :
        ember += 3
        en = input ("Hova szeretnél terjeszkedni?")
        if en == "Dabas" :
            print("Mehet!")
        ember += 3
    elif en == "Budapest" :
            print("Az drága lesz... de mehet!")
    ember -= 2
        
    en = input ("Mi legyen az uj hely neve?")
    if en == "nem tudom" :
        print("Hát énse")
        ember -= 1
        break 
    elif en == "Dabas car kft" :
        print("Hát legyen !")
        ember += 1
    elif en == "Budapest car kft" :
        print("Nagyon luxy !")
        ember += 1
        
    