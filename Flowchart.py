#Sistema di Selezione
print("     Flowchart:\n 0=lingua\n 1=uguali\n 2=diviso_0\n 3=area rettangolo\n 4=area triangolo\n 5=maggiore-minore\n 6=pari e dispari\n 7=media negativa\n 8=ticket\n 9=minmaxmw\n 10=510100\n 11=mediaw")
seleziona = input("Seleziona Flowchart: ")

#Flowchart

#Lingua
def lingua():
    linguasel = input("Seleziona Lingua:")
    if linguasel == "0":
        print("Ciao!")
    if linguasel == "1":
        print("こんにちは!")
    if linguasel == "2":
        print("Hello!")

#Uguali
def uguali():
    num1= input("Primo Numero: ")
    num2= input("Secondo Numero: ")
    num3= input("Terzo Numero: ")
    num1Int= int(num1)
    num2Int= int(num2)
    num3Int= int(num3)
    if num1Int == num2Int:
        print("Il Primo e il Secondo sono uguali")
    if num1Int == num3Int:
        print("Il primo e il terzo sono uguali")
    if num2Int == num3Int:
        print("Il terzo e il secondo sono uguali")

#Diviso 0
def diviso_0():
    num1_0= input("Primo Numero: ")
    num2_0= input("Secondo Numero: ")
    num1_0Int= int(num1_0)
    num2_0Int= int(num2_0)
    if num2_0Int == 0:
        print("Non si può fare!")
    else:
        Risultato= num1_0Int / num2_0Int
        print("Risulta:")
        print(Risultato)

#Area Rettangolo
def area_rettangolo():
    num1_r= input("Inserisci il valore della Base: ")
    num2_r= input("Inserisci il valore dell'Altezza: ")
    num1_rInt= int(num1_r)
    num2_rInt= int(num2_r)
    AreaR= num1_rInt*num2_rInt
    print("Area=")
    print(AreaR)

#Area Triangolo
def area_triangolo():
    num1_t= input("Inserisci il valore della Base ")
    num2_t= input("Inserisci il valore dell'Altezza ")
    num1_tInt= int(num1_t)
    num2_tInt= int(num2_t)
    AreaT= (num1_tInt*num2_tInt)/2
    print("Area=")
    print(AreaT)

#Maggiore-Minore
def maggiore_minore():
    num1mm= input("Primo Numero: ")
    num2mm= input("Secondo Numero: ")
    num3mm= input("Terzo Numero: ")
    num1mmInt= int(num1mm)
    num2mmInt= int(num2mm)
    num3mmInt= int(num3mm)
    #Minore
    if num1mmInt<num2mmInt:
        minore= num1mmInt
    else:
        minore= num2mmInt
    if minore<num3mmInt:
        minore= minore
    else:
        minore= num3mmInt
    #Maggiore
    if num1mmInt>num2mmInt:
        maggiore= num1mmInt
    else:
        maggiore= num2mmInt
    if maggiore>num3mmInt:
        maggiore= maggiore
    else:
        maggiore= num3mmInt
    print("Il Minore è:")
    print(minore)
    print("Il Maggiore è:")
    print(maggiore)

#Pari e Dispari
def pari_e_dispari():
    N= input("Numero: ")
    NInt= int(N)
    Resto= NInt%2
    if Resto == 0:
        print("il numero è pari")
    else:
        print("il numero è dispari")

#Media Negativa
def media_negativa():
    num1ned= input("Primo Numero:")
    num2ned= input("Secondo Numero:")
    num3ned= input("Terzo Numero:")
    num4ned= input("Quarto Numero:")
    contatore= 0
    somma= 0
    num1nedInt= int(num1ned)
    num2nedInt= int(num2ned)
    num3nedInt= int(num3ned)
    num4nedInt= int(num4ned)
    if num1nedInt > 0:
        somma= somma+num1nedInt
        contatore= contatore+1
    if num2nedInt > 0:
        somma= somma+num2nedInt
        contatore= contatore+1
    if num3nedInt > 0:
        somma= somma+num3nedInt
        contatore= contatore+1
    if num4nedInt > 0:
        somma= somma+num4nedInt
        contatore= contatore+1    
    if contatore > 0:
        media= somma/contatore
        print("La media è: ")
        print(media)
    else:
        print("Non ci sono numeri positivi")

#Ticket
def ticket():
    eta= input("Quanti anni hai? ")
    etaInt= int(eta)
    prezzo=12
    if etaInt>10: 
        if etaInt>16:
            if etaInt>75:
                prezzoa= prezzo*(50/100)
                print("Il prezzo è:")
                print(prezzoa)
            else:
                print("Il prezzo è:")
                print(prezzo)
        else:
            prezzor= prezzo*(20/100)
            print("Il prezzo è:")
            print(prezzor)
    else:
        print("Il prezzo del biglietto è gratuito")

#MinMaxMW
def min_max_m_w():
    numw= input("Inserisci Numero: ")
    numwInt= int(numw)
    cw= 0
    nummass= 0
    nummin= numwInt
    sommaw= 0
    while (numwInt != 0):
        sommaw= sommaw + numwInt
        numw= input("Inserisci Numero: ")
        numwInt= int(numw)
        cw= cw+1
        if numwInt > nummass:
            nummass=numwInt
        if numwInt < nummin:
            if numwInt!= 0:
                nummin= numwInt
    mediammw= sommaw/cw
    print("La media è: ")
    print(mediammw)
    print("Il minimo è: ")
    print(nummin)
    print("Il massimo è: ")
    print(nummass)

#510100
def cinque_dieci_cento():
    somma510100= 0
    num510100= 10
    while (num510100 <= 100):
        somma510100= somma510100 + num510100
        num510100= num510100 + 5
    print("La somma dei multipli di 5 tra 10 e 100 è:")
    print(somma510100)

#MediaW
def media_w():
    numww= input("Inserisci il numero: ")
    numwwInt= int(numww)
    sommaww= 0
    cww= 0
    while (numwwInt != 0):
        sommaww= sommaww + numwwInt
        numww= input("Inserisci il numero: ")
        numwwInt= int(numww)
        cww= cww + 1
    print("La somma è:")
    print(sommaww)
    mediaww= sommaww/cww
    print("La media è:")
    print(mediaww)

#Selezionamento
if seleziona == "0":
     lingua()
else:
    if seleziona == "1":
        uguali()
    else:
        if seleziona == "2":
            diviso_0()
        else:
            if seleziona == "3":   
                area_rettangolo()
            else:
                if seleziona == "4":
                    area_triangolo()
                else:
                    if seleziona == "5":
                        maggiore_minore()
                    else:    
                        if seleziona == "6":
                            pari_e_dispari()
                        else:
                            if seleziona == "7":
                                media_negativa()
                            else:
                                if seleziona == "8":
                                    ticket()
                                else:
                                    if seleziona == "9":
                                        min_max_m_w()
                                    else:
                                        if seleziona == "10":
                                            cinque_dieci_cento()
                                        else:
                                            if seleziona == "11":
                                                media_w()
                                            else:
                                                 print("La scelta non è valida!")