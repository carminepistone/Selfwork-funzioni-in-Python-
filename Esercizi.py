#!/usr/bin/env python
# coding: utf-8

# #30 Esercizi Python
# 
# ## Orientamento
# - Questo notebook di codice è composto da celle. Ogni cella contiene testo o codice Python.
# - Per eseguire una cella di codice, clicca sull'icona "pulsante di esecuzione" a sinistra della cella
# - Ogni riga di *assert* è sia un esempio che un test che verifica la presenza e la funzionalità dell'esercizio richiesto.
# 
# 
# ## Struttura
# - Ogni cella inizia con una descrizione del problema che descrive l'esercizio da completare.
# - Sotto ogni descrizione del problema, dovrai scrivere il codice per produrre una risposta.
# - Le righe **assert** verificano che il tuo codice risolva il problema in modo appropriato.
# - Non alterare o eliminare i test di asserzione, poiché forniscono test automatici.
# - Molti esercizi dipenderanno dalle soluzioni precedenti correttamente completate.
# - La linea `print("Esercizion n completato")` verrà eseguita solo se la tua soluzione supera i test di asserzione.
# - Assicurati di creare soluzioni programmatiche che funzionino per tutti gli input:
# - Ad esempio, `is_even(2)` restituisce `True`, ma la tua funzione dovrebbe funzionare per tutti i numeri pari, sia positivi che negativi.
# 
# 
# ## Guida
# - __Siccome non puoi modificare direttamente questo file, vai su File > Salva una copia su Drive e poi modificalo. In questo modo tu e i tuoi colleghi avrete sempre un file master pulito.__
# - Fai fare il lavoro a Python per te. Ad esempio, se l'esercizio ti chiede di invertire una lista di numeri, il tuo compito è trovare il modo.Ad esempio, è facile per una persona invertire manualmente la lista `[1, 2, 3]`, ma immagina di dover invertire una lista di un milione di elementi o ordinare una lista di anche solo cento elementi.
# - Salva spesso cliccando il pulsante blu "Salva".
# - Se hai bisogno di cancellare l'output o ripristinare il notebook, vai su "Esegui" e poi "Riavvia Sessione" per cancellare eventuali messaggi di errore.
# - Non spostare o alterare le righe di codice che contengono le istruzioni `assert`. Queste sono ciò che esegue la tua soluzione e ne testa l'output reale rispetto agli output attesi.
# - Cerca di capire il problema prima di cercare di risolverlo. Puoi spiegare il problema a qualcun altro? Puoi spiegare la soluzione?
# - Rallenta e leggi eventuali messaggi di errore che incontri. I messaggi di errore forniscono indicazioni su come risolvere l'errore. In caso di dubbio, inserisci l'esatto errore in un motore di ricerca e cerca risultati che facciano riferimento a un problema identico o simile.
# 
# ## Come Scoprire Come Fare Qualcosa in Python
# 1. Il primo passo è assicurarti di sapere cosa chiede il problema.
# 2. Il secondo passo è determinare, in inglese (o nella tua prima lingua parlata), quali passaggi devi compiere.
# 3. Usa un motore di ricerca per cercare esempi di codice per problemi identici o simili.
# 
# Uno dei modi migliori per scoprire come fare cose in Python è usare un motore di ricerca. Vai al tuo motore di ricerca preferito e cerca "how to reverse a list in Python" o "how to sort a list in Python". È così che sia gli studenti che i professionisti trovano risposte ed esempi tutto il tempo. Cerca ciò che vuoi e aggiungi "in Python" e otterrai molti esempi di codice. Cercare "How to sum a list of numbers in Python" è un modo molto efficace per scoprire esattamente come eseguire quel compito.

# In[1]:


# Esempio:
# Decommenta la riga qua sotto per eseguire questa cella senza errori.
# l'hashtag "#" all'inizio di una riga di codice Python la commenta, rimuovendolo la riga verrà decommentata.
# le istruzioni commentate non vengono eseguite
ho_capito = True

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert ho_capito == True
# "Se vedi un NameError, vuol dire che la variabile non è stata creata e non è stato assegnato un valore. Un 'Assertion Error' significa che il valore non è corretto e che il risultato non è quello previsto."
print("Esercizio 0 Corretto") # Questa riga permette di stampare un messaggio di successo quando completerai l'esercizio correttamente.


# In[2]:


# Esercizio 1
#1. Crea una funzione chiamata area_cerchio() che restituisca l’area di un cerchio dato il suo raggio;
#HINT: puoi importare l'oggetto math "import math" per poter richiamare il valore esatto del pi greco "math.pi"
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

import math

def area_cerchio(raggio):
    return math.pi * raggio ** 2

print(area_cerchio(5))


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert area_cerchio(2) == 12.566370614359172, "Area restituita non corretta. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 1 Corretto")


# In[3]:


# Esercizio 2
#2. Crea una funzione chiamata ipotenusa() che restituisca l’ipotenusa di un triangolo rettangolo dati i suoi cateti
#HINT: puoi importare l'oggetto math "import math" per poter calcolare la radice quadrata di un numero "math.sqrt()"
#HINT: ipotenusa = radice quadrata di (catetoA^2 + catetoB^2)
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

import math

def ipotenusa(cateto_a, cateto_b):
    return math.sqrt(cateto_a ** 2 + cateto_b ** 2)

print(ipotenusa(3, 4))



# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert ipotenusa(3,4) == 5, "Ipotenusa restituita non corretta. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 2 Corretto")


# In[4]:


# Esercizio 3
#3. Scrivere una funzione chiamata rand() che generi un numero random  intero fra un min e un max assegnati (compresi).
#HINT: importando l'oggetto "random" si può utilizzare il suo metodo "random.randint()"
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

import random

def rand(min, max):
    return random.randint(min, max)

print(rand(1, 10))



# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
test = rand(1,3)
assert test == 1 or test == 2 or test == 3, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 3 Corretto")


# In[5]:


# Esercizio 4
#4. Scrivi una funzione che permetta di stampare tutti i numeri da 0 a 100:
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

def print_numbers():
    for i in range(101):
        print(i)

print_numbers()




# In[3]:


# Esercizio 5
#5. Definisci una funzione chiamata iniziali() che trasformi un nome nelle sue iniziali
#ES. Tizio Caio = T.C.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


def initials(name):
    words = name.split()
    return ".".join([word[0].upper() for word in words]) + "."

print(initials("Carmine Pistone"))


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert initials("Carmine Pistone") == "C.P.", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 5 Corretto")


# In[4]:


# Esercizio 6
#6. Scrivere una funzione isTriangle() che , assegnati 3 numeri, restituisca True se i tre numeri possono essere i lati di un triangolo, False altrimenti.
#quando tre numeri possono essere tre lati di un triangolo?
#Dati tre numeri , questi possono essere i lati di un triangolo se ognuno di questi è maggiore della differenza degli altri due (in valore assoluto) e minore della loro somma.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

def isTriangle(a, b, c):
    return a < b + c and b < a + c and c < a + b

print(isTriangle(3, 4, 5))
print(isTriangle(1, 2, 10))



# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert isTriangle(1,1,1) == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isTriangle(1,99,1) == False, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 6 Corretto")


# In[5]:


# Esercizio 7
#7. CONGETTURA DI COLLATZ: preso un numero naturale maggiore di 1 , se questo è pari dividilo per due, se dispari, moltiplica per tre e aggiungi 1.
#Qualunque sia il numero di partenza , l'algoritmo termina sempre ad 1.
#Scrivi una funzione collatz() che implementi l'algoritmo e ritorni una lista con il valore calcolato ad ogni interazione.
#ES: collatz(10) => [10 ,5 ,16 ,8 ,4 ,2 ,1]
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


def collatz(n):
    lista = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = n * 3 + 1
        lista.append(n)
    return lista

print(collatz(10))


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert collatz(10) == [10 ,5 ,16 ,8 ,4 ,2 ,1], "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 7 Corretto")


# In[6]:


# Esercizio 8
#8. FIZZ BUZZ:  Scrivere un programma che stampi in console tutti i numeri da uno a cento.
#Ma se il numero è multiplo di 3, non deve mostrare il numero ma “Fizz", se il numero è multiplo di 5 deve mostrare "Buzz" se è multiplo di 3 e 5 (15) deve mostrare “FizzBuzz"
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


def fizzBuzz():
    for i in range(1, 101):
        if i % 15 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

fizzBuzz()



# In[7]:


# Esercizio 9
#9. Scrivere una funzione chiamata fibonacci() che, assegnato un numero n , ritorni la successione di Fibonacci fino all'n-simo numero sotto forma di lista.
#ES: fibonacci(4) => [0,1,1,2], o fibonacci(10) => [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
#In matematica, la successione di Fibonacci (detta anche successione aurea) è una successione di numeri interi in cui ciascun numero è la somma dei due precedenti,
#eccetto i primi due che sono, per definizione, 0 e 1.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


def fibonacci(n):
    lista = [0, 1]
    for i in range(2, n):
        lista.append(lista[-1] + lista[-2])
    return lista[:n]

print(fibonacci(4))   # [0, 1, 1, 2]
print(fibonacci(10))  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34], "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 9 Corretto")


# In[8]:


# Esercizio 10
#10. Scrivere una funzione isPrime() che, assegnato un numero n , ritorni se True se è primo, False altrimenti.
#quando un numero è primo? quando è divisibile soltanto per 1 e se stesso
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

def isPrime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(isPrime(7))   # True
print(isPrime(10))  # False



# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert isPrime(37) == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isPrime(83) == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isPrime(85) == False, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 10 Corretto")


# In[9]:


# Esercizio 11
#11. Scrivi una funzione con un max e un min , più altri 3 parametri (n1,n2,n3) che ci stampino 3 stringhe con frasi diverse se multipli. Se no stampi il numero.
#ES: multipli(0,10,3,2,5) =>
# 0 é un multiplo di 3
# 1
# 2 é un multiplo di 2
# 3 é un multiplo di 3
# 4 é un multiplo di 2
# 5 é un multiplo di 5
# 6 é un multiplo di 3
# 7
# 8 é un multiplo di 2
# 9 é un multiplo di 3
# 10 é un multiplo di 2
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

def multipli(min, max, n1, n2, n3):
    for i in range(min, max + 1):
        if i % n1 == 0:
            print(f"{i} è un multiplo di {n1}")
        elif i % n2 == 0:
            print(f"{i} è un multiplo di {n2}")
        elif i % n3 == 0:
            print(f"{i} è un multiplo di {n3}")
        else:
            print(i)

multipli(0, 10, 3, 2, 5)





# In[10]:


# Esercizio 12
#12. Scrivi una funzione chiamata sommaMedia() che calcoli la somma e la media di tre numeri assegnati.
#Se la somma è pari ritornare la somma, altrimenti ritornare la media.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

def sommaMedia(a, b, c):
    somma = a + b + c
    media = somma / 3
    if somma % 2 == 0:
        return somma
    else:
        return media

print(sommaMedia(2, 4, 6))
print(sommaMedia(1, 2, 3))  



# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert sommaMedia(1,2,3) == 6, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert sommaMedia(3,3,3) == 3, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 12 Corretto")


# In[11]:


# Esercizio 13
#13. Scrivi un programma che calcoli i giorni mancanti fino a capodanno:
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


from datetime import date

def daysUntilNewYear():
    today = date.today()
    new_year = date(today.year + 1, 1, 1)
    days = (new_year - today).days
    print(f"Mancano {days} giorni a Capodanno!")

daysUntilNewYear()




# In[13]:


# Esercizio 14
#14. Scrivi una funzione chiamata fattoriale() che calcoli in maniera iterativa (usando un ciclo) il fattoriale di un numero preso in input.
#il fattoriale di un numero si trova moltiplicando tutti i numeri naturali che lo precedono (escluso lo zero), con il numero stesso incluso.
# Esempio:
# Input: n = 5
# Output: 120
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


def fattoriale(n):
    risultato = 1
    for i in range(1, n + 1):
        risultato *= i
    return risultato

print(factorial(5))


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert fattoriale(5) == 120, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert fattoriale(9) == 362880, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 14 Corretto")


# In[14]:


# Esercizio 15
#15. Scrivere una funzione randomNumbers(n,min,max) che generi una lista formata da n numeri interi random, fra un min ed un max.
#ES: randomNumbers(5,3,5) => [4,3,5,3,4]
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

import random

def randomNumbers(n, min, max):
    return [random.randint(min, max) for _ in range(n)]

print(randomNumbers(5, 3, 5))  # [4, 3, 5, 3, 4]



# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
test = randomNumbers(100,3,5)
for n in test:
  assert n > 2 and n < 6, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 15 Corretto")


# In[15]:


# Esercizio 16
#16. Crea una funzione randomNumbersPari(n) che generi N numeri random interi tra 1 e 100 e creare una lista formata dai soli numeri pari generati.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


import random

def randomNumbersPari(n):
    numeri = [random.randint(1, 100) for _ in range(n)]
    return [x for x in numeri if x % 2 == 0]

print(randomNumbersPari(10))



# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
test = randomNumbersPari(100)
for n in test:
  assert n % 2 == 0, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 16 Corretto")


# In[ ]:


# Esercizio 17
#17. Scrivi una Funzione che data una lista di numeri, calcoli la media dei valori e restituisca in output la media e tutti i valori minori della media.
#Esempio:
#Input: a = [3, 5, 10, 2, 8]
#Output: media = 5.6, valori minori = [3, 5, 2] */
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

def belowAverage(lista):
    media = sum(lista) / len(lista)
    minori = [x for x in lista if x < media]
    print(f"media = {media}, valori minori = {minori}")

belowAverage([3, 5, 10, 2, 8])




# In[16]:


# Esercizio 18
#18. Scrivi una funzione nCifre(n) che dato un numero intero (massimo 9999) conti da quante cifre è formato.
# Esempi:
#Input: numero = 9
#Output:return "1 cifra"
#Input: numero = 245
#Output:return "3 cifre"
#SCRIVI IL TUO CODICE A PARTIRE DA QUA



def nCifre(n):
    cifre = len(str(n))
    if cifre == 1:
        return "1 cifra"
    else:
        return f"{cifre} cifre"

print(nCifre(9))
print(nCifre(245))


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert nCifre(2) == "1 cifra", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert nCifre(33) == "2 cifre", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert nCifre(478) == "3 cifre", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 18 Corretto")


# In[17]:


# Esercizio 19
#19. Crea una funzione riduci(list1,list2,operazione) che date due liste di 10 elementi ed il tipo di operazione aritmetica da effettuare, una delle seguenti:
#   addizione    sottrazione    moltiplicazione    divisione
#Esegua il calcolo tra ogni elemento dei due list, salvando ciascun risultato in una terza list di appoggio
#Esempio: Input: list1 = [3, 7, 2, 5, 8, 1, 2, 5, 6, 4], list2 = [9, 3, 1, 4, 7, 6, 5, 10, 1, 5], operazione = "addizione"
#         Output: return [12, 10, 3, 9, 15, 7, 7, 15, 7, 9].
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

def riduci(list1, list2, operazione):
    risultato = []
    for a, b in zip(list1, list2):
        if operazione == "addizione":
            risultato.append(a + b)
        elif operazione == "sottrazione":
            risultato.append(a - b)
        elif operazione == "moltiplicazione":
            risultato.append(a * b)
        elif operazione == "divisione":
            risultato.append(a / b)
    return risultato

list1 = [3, 7, 2, 5, 8, 1, 2, 5, 6, 4]
list2 = [9, 3, 1, 4, 7, 6, 5, 10, 1, 5]

print(riduci(list1, list2, "addizione"))



# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert riduci([3, 7, 2, 5, 8, 1, 2, 5, 6, 4],[9, 3, 1, 4, 7, 6, 5, 10, 1, 5],"addizione") == [12, 10, 3, 9, 15, 7, 7, 15, 7, 9], "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 19 Corretto")


# In[ ]:


# Esercizio 20
#20. Scrivere una funzione longerWord(string) che accetti una stringa e restituisca la parola più lunga.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA





# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert longerWord("ciao a tutti") == "tutti", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 20 Corretto")


# In[23]:


# Esercizio 21
#21. Scrivere una funzione contaVocali(stringa) che assegnata una stringa, restituisca il numero di vocali presenti. (attenzione alle maiuscole!).
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

def contaVocali(string):
    vocali = "aeiouAEIOU"
    return sum(1 for c in string if c in vocali)

print(contaVocali("ciAo come stai oggi"))



# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert contaVocali("ciAo") == 3, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 21 Corretto")


# In[24]:


# Esercizio 22
#22. Scrivere una funzione sommaNaturali(n) che, assegnato un numero, calcoli la somma di tutti i numeri naturali da 1 fino al numero assegnato. Esempio 4 ==> 1+2+3+4 = 10.
#HINT: Gauss potrebbe venirci in aiuto
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


def sommaNaturali(n):
    return n * (n + 1) // 2



# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert sommaNaturali(4) == 10, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert sommaNaturali(10) == 55, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 22 Corretto")


# In[25]:


# Esercizio 23
#23. Data una lista di numeri , crea una funzione isEven(list) che sommi tutti gli elementi contenuti e restituisca True se la loro somma è pari,
#altrimenti restituisca False
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


def isEven(list):
    return sum(list) % 2 == 0

print(isEven([1, 2, 3, 4]))
print(isEven([1, 2, 3]))
print(isEven([1, 2, 4]))


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert isEven([1,2,3,4,5,6,7,8,9,10,11]) == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isEven([1,2,3,4,5,6,7,8,9,10]) == False, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 23 Corretto")


# In[26]:


# Esercizio 24
#24.  Scrivi una funzione century(anno) che dato l'anno corrente restituisca in che secolo ci troviamo
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

def century(anno):
    return (anno + 99) // 100

print(century(2024))
print(century(1999))


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert century(2024) == 21, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert century(1999) == 20, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 24 Corretto")


# In[27]:


# Esercizio 25
#25. Crea una funzione boolTranslate(bool) che dato un booleano restituisca 'Yes' se il booleano é True, altrimenti 'No'.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


def boolTranslate(bool):
    return "Yes" if bool else "No"

print(boolTranslate(True))
print(boolTranslate(False))


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert boolTranslate(False) == 'No', "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert boolTranslate(True) == 'Yes', "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 25 Corretto")


# In[29]:


# Esercizio 26
#26. Data una lista di numeri interi crea una funzione countPositivesSumNegatives(list) che:
#restituisca un list dove il primo elemento è il numero di positivi ed il secondo è il numero di negativi.
#0 non è considerato ne positivo ne negativo, se la list è vuota oppure null restituire una lista vuota.
# ES:
# input => [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15],  return => [10, -65].
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


def countPositivesSumNegatives(list):
    if not list:
        return []
    positivi = len([x for x in list if x > 0])
    somma_negativi = sum(x for x in list if x < 0)
    return [positivi, somma_negativi]

print(countPositivesSumNegatives([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15]))


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert countPositivesSumNegatives([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15]) == [10, -65], "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 26 Corretto")


# In[34]:


# Esercizio 27
#27. Scrivi una funzione includes(list, el) che:
#a partire da un elemento e una lista di elementi dica in output se l'elemento passato sia presente o meno nella lista
#(nonostante possiamo comunque ottenere questa informazione con l'operatore "in").
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


def includes(list, el):
    for item in list:
        if item == el:
            return True
    return False

print(includes([20,'banana',True], 'banana'))



# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert includes([20,'banana',True], 'banana') == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 27 Corretto")


# In[35]:


# Esercizio 28
#28. Scrivi una funzione indexOf(list, el) che:
#data una lista e un elemento, qualora l'elemento sia presente nella lista, il programma dovrà comunicarci l'indice dell'elemento
#altrimenti retituisca -1
#(nonostante possiamo comunque ottenere questa informazione con il metodo "index()").
#SCRIVI IL TUO CODICE A PARTIRE DA QUA


def indexOf(list, el):
    for i in range(len(list)):
        if list[i] == el:
            return i
    return -1


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert indexOf([20,'banana',True], 'banana') == 1, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert indexOf([20,'banana',True], 'pesca') == -1, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 28 Corretto")


# In[36]:


# Esercizio 29
#29. Scrivi una semplice funzione che, data una lista di numeri, fornisca in output un istogramma basato su questi numeri, usando asterischi per disegnarlo.
#Data ad esempio la lista [3, 7, 9, 5], la funzione dovrà produrre questa sequenza:
# ***
#
# *******
#
# *********
#
# *****
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

def histogram(lista):
    for n in lista:
        print("*" * n)
        print()

histogram([3, 7, 9, 5])




# In[37]:


# Esercizio 30
#30. Scrivi una funzione isPalindrome(string) che prenda in input una stringa e restituisca TRUE se è palindroma, FALSE se non lo è.
#Attenzione a spazi, segni di punteggiatura e maiuscole
#ES:
# Input: "i topi non avevano nipoti"
# Output: True
# Input: "Ab ./B a"
# Output: True
#SCRIVI IL TUO CODICE A PARTIRE DA QUA

def isPalindrome(string):
    cleaned = ''.join(c.lower() for c in string if c.isalpha())
    return cleaned == cleaned[::-1]

print(isPalindrome("Ab ./B a"))
print(isPalindrome("Hackademy"))




# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert isPalindrome("Ab ./B a") == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isPalindrome("Hackademy") == False, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 30 Corretto")


# ##Soluzioni

# In[ ]:


# Esercizio 1
#1. Crea una funzione chiamata area_cerchio() che restituisca l’area di un cerchio dato il suo raggio;
#HINT: puoi importare l'oggetto math "import math" per poter richiamare il valore esatto del pi greco "math.pi"
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
import math
def area_cerchio(raggio):
  return math.pi * raggio ** 2

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert area_cerchio(2) == 12.566370614359172, "Area restituita non corretta. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 1 Corretto")


# In[ ]:


# Esercizio 2
#2. Crea una funzione chiamata ipotenusa() che restituisca l’ipotenusa di un triangolo rettangolo dati i suoi cateti
#HINT: puoi importare l'oggetto math "import math" per poter calcolare la radice quadrata di un numero "math.sqrt()"
#HINT: ipotenusa = radice quadrata di (catetoA^2 + catetoB^2)
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
import math
def ipotenusa(c1,c2):
  return math.sqrt((c1**2)+ (c2**2))

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert ipotenusa(3,4) == 5, "Ipotenusa restituita non corretta. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 2 Corretto")


# In[ ]:


# Esercizio 3
#3. Scrivere una funzione chiamata rand() che generi un numero random  intero fra un min e un max assegnati (compresi).
#HINT: importando l'oggetto "random" si può utilizzare il suo metodo "random.randint()"
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
import random
def rand(max,min):
  return random.randint(max,min)

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
test = rand(1,3)
assert test == 1 or test == 2 or test == 3, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 3 Corretto")


# In[ ]:


# Esercizio 4
#4. Scrivi una funzione che permetta di stampare tutti i numeri da 0 a 100:
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def printNums(first,last):
  for i in range(first,last+1):
    print(i)
printNums(0,100)


# In[ ]:


# Esercizio 5
#5. Definisci una funzione chiamata iniziali() che trasformi un nome nelle sue iniziali
#ES. Tizio Caio = T.C.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def iniziali(nome):
  result = ""
  names = nome.split(' ')
  for name in names:
    result += name[0].upper()+'.'
  return result

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert iniziali("Tizio Caio") == "T.C.", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 5 Corretto")


# In[ ]:


# Esercizio 6
#6. Scrivere una funzione isTriangle() che , assegnati 3 numeri, restituisca True se i tre numeri possono essere i lati di un triangolo, False altrimenti.
#quando tre numeri possono essere tre lati di un triangolo?
#Dati tre numeri , questi possono essere i lati di un triangolo se ognuno di questi è maggiore della differenza degli altri due (in valore assoluto) e minore della loro somma.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def isTriangle(a,b,c):
  return ( a > (b-c) and a < (b+c)) and (b > (a-c) and b < (a+c)) and (c > (a-b) and c < (a+b))

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert isTriangle(1,1,1) == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isTriangle(1,99,1) == False, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 6 Corretto")


# In[ ]:


# Esercizio 7
#7. CONGETTURA DI COLLATZ: preso un numero naturale maggiore di 1 , se questo è pari dividilo per due, se dispari, moltiplica per tre e aggiungi 1.
#Qualunque sia il numero di partenza , l'algoritmo termina sempre ad 1.
#Scrivi una funzione collatz() che implementi l'algoritmo e ritorni un array con il valore calcolato ad ogni interazione.
#ES: collatz(10) => [10 ,5 ,16 ,8 ,4 ,2 ,1]
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def collatz(n):
  result = [n]
  while n > 1:
    if n % 2 == 0:
      n /= 2
    else:
      n = n * 3 + 1
    result.append(n)
  return result

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert collatz(10) == [10 ,5 ,16 ,8 ,4 ,2 ,1], "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 7 Corretto")


# In[ ]:


# Esercizio 8
#8. FIZZ BUZZ:  Scrivere un programma che stampi in console tutti i numeri da uno a cento.
#Ma se il numero è multiplo di 3, non deve mostrare il numero ma “Fizz", se il numero è multiplo di 5 deve mostrare "Buzz" se è multiplo di 3 e 5 (15) deve mostrare “FizzBuzz"
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
for i in range(1, 101):
  if i % 3 == 0 and i % 5 == 0:
    print("FizzBuzz")
  elif i % 3 == 0 :
    print("Fizz")
  elif i % 5 == 0:
    print("Buzz")
  else:
    print(i)


# In[ ]:


# Esercizio 9
#9. Scrivere una funzione chiamata fibonacci() che, assegnato un numero n , ritorni la successione di Fibonacci fino all'n-simo numero sotto forma di array.
#ES: fibonacci(4) => [0,1,1,2], o fibonacci(10) => [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
#In matematica, la successione di Fibonacci (detta anche successione aurea) è una successione di numeri interi in cui ciascun numero è la somma dei due precedenti,
#eccetto i primi due che sono, per definizione, 0 e 1.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def fibonacci(n):
  result=[0,1]
  for i in range(2,n):
    result.append(result[i-1]+result[i-2])
  return result

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34], "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 9 Corretto")


# In[ ]:


# Esercizio 10
#10. Scrivere una funzione isPrime() che, assegnato un numero n , ritorni se True se è primo, False altrimenti.
#quando un numero è primo? quando è divisibile soltanto per 1 e se stesso
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def isPrime(n):
  if n == 1:
    return False
  if n == 2:
    return True
  for i in range(2,n):
    if n % i == 0:
      return False
  return True

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert isPrime(37) == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isPrime(83) == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isPrime(85) == False, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 10 Corretto")


# In[ ]:


# Esercizio 11
#11. Scrivi una funzione con un max e un min , più altri 3 parametri (n1,n2,n3) che ci stampino 3 stringhe con frasi diverse se multipli. Se no stampi il numero.
#ES: multipli(0,10,3,2,5) =>
# 0 é un multiplo di 3
# 1
# 2 é un multiplo di 2
# 3 é un multiplo di 3
# 4 é un multiplo di 2
# 5 é un multiplo di 5
# 6 é un multiplo di 3
# 7
# 8 é un multiplo di 2
# 9 é un multiplo di 3
# 10 é un multiplo di 2
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def multipli(min,max,n1,n2,n3):
  for i in range(min,max+1):
    if i % n1 == 0:
      print(f"{i} é un multiplo di {n1}")
    elif i % n2 == 0 :
      print(f"{i} é un multiplo di {n2}")
    elif i % n3 == 0:
      print(f"{i} é un multiplo di {n3}")
    else:
      print(i)
multipli(0,100,3,2,5)


# In[ ]:


# Esercizio 12
#12. Scrivi una funzione chiamata sommaMedia() che calcoli la somma e la media di tre numeri assegnati.
#Se la somma è pari ritornare la somma, altrimenti ritornare la media.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def sommaMedia(n1,n2,n3):
  somma = n1 + n2 + n3
  if somma % 2 == 0:
    return somma
  return somma / 3

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert sommaMedia(1,2,3) == 6, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert sommaMedia(3,3,3) == 3, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 12 Corretto")


# In[ ]:


# Esercizio 13
#13. Scrivi un programma che calcoli i giorni mancanti fino a capodanno:
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
from datetime import date
oggi = date.today()#prendo la data di oggi
end_of_year = date(oggi.year, 12, 31)#salvo in una variabile la data di capodanno dell'anno corrente
print(f"Mancano {(end_of_year - oggi).days} giorni a capoDanno")#creo una nuova data risultante dalla data di oggi sotratta alla data di capodanno e ne prendo solo la proprietà 'days'


# In[ ]:


# Esercizio 14
#14. Scrivi una funzione chiamata fattoriale() che calcoli in maniera iterativa (usando un ciclo) il fattoriale di un numero preso in input.
#il fattoriale di un numero si trova moltiplicando tutti i numeri naturali che lo precedono (escluso lo zero), con il numero stesso incluso.
# Esempio:
# Input: n = 5
# Output: 120
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def fattoriale(n):
  for i in range(1,n):
    n *= i
  return n

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert fattoriale(5) == 120, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert fattoriale(9) == 362880, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 14 Corretto")


# In[ ]:


# Esercizio 15
#15. Scrivere una funzione randomNumbers(n,min,max) che generi un array formato da n numeri interi random, fra un min ed un max.
#ES: randomNumbers(5,3,5) => [4,3,5,3,4]
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
import random
def randomNumbers(n,min,max):
  arr = []
  for i in range(0,n):
    arr.append(random.randint(min,max))
  return arr

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
test = randomNumbers(100,3,5)
for n in test:
  assert n > 2 and n < 6, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 15 Corretto")


# In[ ]:


# Esercizio 16
#16. Crea una funzione randomNumbersPari(n) che generi N numeri random interi tra 1 e 100 e creare un array formato dai soli numeri pari generati.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
import random
def randomNumbersPari(n):
  arr = []
  for i in range(0,n):
    randomNumber = random.randint(1,100)
    if randomNumber % 2 == 0:
      arr.append(randomNumber)
  return arr

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
test = randomNumbersPari(100)
for n in test:
  assert n % 2 == 0, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 16 Corretto")


# In[ ]:


# Esercizio 17
#17. Scrivi una Funzione che dato un array di numeri, calcoli la media dei valori e restituisca in output la media e tutti i valori minori della media.
#Esempio:
#Input: a = [3, 5, 10, 2, 8]
#Output: media = 5.6, valori minori = [3, 5, 2] */
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def printLowerThanAverage(arr):
  somma = 0
  minori = []
  for n in arr:
    somma += n
  media = somma / len(arr)
  for n in arr:
    if n < media:
      minori.append(n)
  print(f"media = {media}, valori minori = {minori}")


# In[ ]:


# Esercizio 18
#18. Scrivi una funzione nCifre(n) che dato un numero intero (massimo 9999) conti da quante cifre è formato.
# Esempi:
#Input: numero = 9
#Output:return "1 cifra"
#Input: numero = 245
#Output:return "3 cifre"
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def nCifre(n):
  if n>=1000 and n < 10000:
    return "4 cifre"
  elif n>=100 and n < 1000:
    return "3 cifre"
  elif n>=10 and n < 100:
    return "2 cifre"
  elif n>-10 and n < 10:
    return "1 cifra"
  else:
    return "numero troppo grande o troppo piccolo"

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert nCifre(2) == "1 cifra", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert nCifre(33) == "2 cifre", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert nCifre(478) == "3 cifre", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 18 Corretto")


# In[ ]:


# Esercizio 19
#19. Crea una funzione riduci(arr1,arr2,operazione) che dati due array di 10 elementi ed il tipo di operazione aritmetica da effettuare, una delle seguenti:
#   addizione    sottrazione    moltiplicazione    divisione
#Esegua il calcolo tra ogni elemento dei due array, salvando ciascun risultato in un terzo array di appoggio
#Esempio: Input: arr1 = [3, 7, 2, 5, 8, 1, 2, 5, 6, 4], arr2 = [9, 3, 1, 4, 7, 6, 5, 10, 1, 5], operazione = "addizione"
#         Output: return [12, 10, 3, 9, 15, 7, 7, 15, 7, 9].
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def riduci(arr1,arr2,operazione):
  result = []
  for i in range(0,10):
    if operazione == 'addizione':
      result.append(arr1[i] + arr2[i])
    elif operazione == 'sottrazione':
      result.append(arr1[i] - arr2[i])
    elif operazione == 'moltiplicazione':
      result.append(arr1[i] * arr2[i])
    elif operazione == 'divisione':
      result.append(arr1[i] / arr2[i])
  return result

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert riduci([3, 7, 2, 5, 8, 1, 2, 5, 6, 4],[9, 3, 1, 4, 7, 6, 5, 10, 1, 5],"addizione") == [12, 10, 3, 9, 15, 7, 7, 15, 7, 9], "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 19 Corretto")


# In[ ]:


# Esercizio 20
#20. Scrivere una funzione longerWord(string) che accetti una stringa e restituisca la parola più lunga.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def longerWord(string):
  array = string.split(' ')
  result = ''
  for word in array:
    if len(word) > len(result):
      result = word
  return result

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert longerWord("ciao a tutti") == "tutti", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 20 Corretto")


# In[ ]:


# Esercizio 21
#21. Scrivere una funzione contaVocali(stringa) che assegnata una stringa, restituisca il numero di vocali presenti. (attenzione alle maiuscole!).
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def contaVocali(stringa):
  conta = 0
  vocali = ["a" , "e" , "i", "o" , "u", "A", "E", "I", "O", "U"]
  frase = list(stringa) #list crea una lista con tutti i char del parametro
  for i in range(0,len(frase)):
    if frase[i] in vocali:
      conta += 1
  return conta

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert contaVocali("ciAo") == 3, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 21 Corretto")


# In[ ]:


# Esercizio 22
#22. Scrivere una funzione sommaNaturali(n) che, assegnato un numero, calcoli la somma di tutti i numeri naturali da 1 fino al numero assegnato. Esempio 4 ==> 1+2+3+4 = 10.
#HINT: Gauss potrebbe venirci in aiuto
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def sommaNaturali(n):
  return n*(n+1)//2#GAUSS s = (n*(n+1))/2)

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert sommaNaturali(4) == 10, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert sommaNaturali(10) == 55, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 22 Corretto")


# In[ ]:


# Esercizio 23
#23. Dato un array di numeri , crea una funzione isEven(array) che sommi tutti gli elementi contenuti e restituisca True se la loro somma è pari,
#altrimenti restituisca False
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def isEven(array):
  somma = 0
  for number in array:
    somma += number
  if somma % 2 == 0:
    return True
  else:
    return False


# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert isEven([1,2,3,4,5,6,7,8,9,10,11]) == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isEven([1,2,3,4,5,6,7,8,9,10]) == False, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 23 Corretto")


# In[ ]:


# Esercizio 24
#24.  Scrivi una funzione century(anno) che dato l'anno corrente restituisca in che secolo ci troviamo
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def century(anno):
  return anno//100 + 1

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert century(2024) == 21, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert century(1999) == 20, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 24 Corretto")


# In[ ]:


# Esercizio 25
#25. Crea una funzione boolTranslate(bool) che dato un booleano restituisca 'Yes' se il booleano é True, altrimenti 'No'.
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def boolTranslate(bool):
  return 'Yes' if bool else 'No' #ternario in Python

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert boolTranslate(False) == 'No', "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert boolTranslate(True) == 'Yes', "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 25 Corretto")


# In[ ]:


# Esercizio 26
#26. Dato un array di numeri interi crea una funzione countPositivesSumNegatives(array) che:
#restituisca un array dove il primo elemento è il numero di positivi ed il secondo è il numero di negativi.
#0 non è considerato ne positivo ne negativo, se l'array è vuoto oppure null restituire un array vuoto.
# ES:
# input => [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15],  return => [10, -65].
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def countPositivesSumNegatives(array):
  count = 0
  sum = 0
  if array == [] or not array:
    return []
  for number in array:
    if number <= 0:
      sum += number
    else:
      count += 1
  return [count, sum]

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert countPositivesSumNegatives([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15]) == [10, -65], "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 26 Corretto")


# In[ ]:


# Esercizio 27
#27. Scrivi una funzione includes(array, el) che:
#a partire da un elemento e una lista di elementi dica in output se l'elemento passato sia presente o meno nella lista
#(nonostante possiamo comunque ottenere questa informazione con l'operatore "in").
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def includes(array, el):
  for element in array:
    if element == el:
      return True
  return False

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert includes([20,'banana',True], 'banana') == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 27 Corretto")


# In[ ]:


# Esercizio 28
#28. Scrivi una funzione indexOf(array, el) che:
#data una lista e un elemento, qualora l'elemento sia presente nella lista, il programma dovrà comunicarci l'indice dell'elemento
#altrimenti retituisca -1
#(nonostante possiamo comunque ottenere questa informazione con il metodo "index()").
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def indexOf(array, el):
  index = -1
  for element in array:
    index += 1
    if element == el:
      return index
  return -1

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert indexOf([20,'banana',True], 'banana') == 1, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert indexOf([20,'banana',True], 'pesca') == -1, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 28 Corretto")


# In[ ]:


# Esercizio 29
#29. Scrivi una semplice funzione che, data una lista di numeri, fornisca in output un istogramma basato su questi numeri, usando asterischi per disegnarlo.
#Data ad esempio la lista [3, 7, 9, 5], la funzione dovrà produrre questa sequenza:
# ***
#
# *******
#
# *********
#
# *****
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
def istogramma(array):
  print(f"Istogramma sui dati forniti {array}:")
  for number in array:
    riga = ''
    for i in range(0,number):
      riga += '*'
    print(riga)
    print('')
#istogramma([3, 7, 9, 5])


# In[ ]:


# Esercizio 30
#30. Scrivi una funzione isPalindrome(string) che prenda in input una stringa e restituisca TRUE se è palindroma, FALSE se non lo è.
#Attenzione a spazi, segni di punteggiatura e maiuscole
#ES:
# Input: "i topi non avevano nipoti"
# Output: True
# Input: "Ab ./B a"
# Output: True
#SCRIVI IL TUO CODICE A PARTIRE DA QUA
import re
def isPalindrome(string):
  # Rimuove tutti i caratteri speciali usando espressioni regolari
  cleanString = re.sub(r'[^A-Za-z0-9\s]', '', string)
  #il metodo .sub() di re permette di modificare una stringa in base a un regex andando a rimpiazzarne i caratteri che corrispondono al pattern regex che passiamo
  #il primo parametro rappresenta il regex
  #il secondo parametro rappresenta il sostituto per i caratteri da sostituire (in questo caso stringa vuota quindi vengono rimossi)
  #il terzo parametro è la stringa di partenza
  cleanStringNoSpaces = ''.join(cleanString.split())
  #rimuove tutti gli spazi splittando la stringa e riunendola
  reversedString = ''.join(reversed(cleanStringNoSpaces))
  #reversed(cleanString) genera i caratteri di cleanString in ordine inverso.
  #''.join(reversed(cleanString)) prende questi caratteri e li unisce in una nuova stringa, senza separatori, creando così una versione invertita di cleanString.
  if (cleanStringNoSpaces.lower() == reversedString.lower()):#restituisce una copia della stringa con tutte le lettere convertite in minuscolo.
    return True
  return False

# Le righe qua sotto testeranno la tua soluzione al problema. Se verrà visualizzato un errore la tua soluzione potrebbe essere incorretta o incompleta.
assert isPalindrome("Ab ./B a") == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isPalindrome("Hackademy") == False, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 30 Corretto")

