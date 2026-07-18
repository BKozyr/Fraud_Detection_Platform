# Fraud Detection Platform

### Opis:
API dla banków do detekcji podejrzanych tranzakcji. 

### Ogólny sposob dzialania:
no wlasnie niewiem do konca, beda uzytkownicy: banki, kazdy bank moze zalozyc sobei jakies konto? 
potem przez dany bank, do banku beda przechodzic przelewy, i bank bedzie sprawdzal cxzy dana tranzakcja jest podejrzana?
analizujemy dana stranzakcje, klasyfikujemy ja, dajemy do jakies bazy danych niewime, ewentualnie zglaszamy blad, albo podejrznaa tranzakcje
potem niewiem jakies api, by to przegladac

1. Kim jest użytkownik?
   - Bank
2. Jak wygląda jedna transakcja?
    - kwota
    - kraj przelewu wychodzącego
    - kraj przelewu wchodzacego
    - waluta
    - godzina
    - id uzytkownika?

3. Co zwraca system?
    - json z informacjami:
      - risk score:
      - status
      - chyba tyle
4. Czy użytkownik ma widzieć historię?
    - tak, potem udostepniamy api bankowi by moc przegldac tranzakcje
5. Jak wygląda sukces projektu?
    - strona intrenrtowa, aplikacja, z mozliwoscia logowania sie
    - przegldanie statystyk, historii, filtrowanie
    - powiadomienia 
    - wysłać transakcję, albo moze caly pakiet?
    - zobaczyć wynik


### ENCJE
- user, Bank
- tranzakcje
- fraud result


- opis obiektu user (bank):
   - id
   - nazwa 
   - typ (bank lokalny, globalny itd)
   - kraj
- tranzakcja
   - id
   - from (user1)
   - to (user2)
   - kraj user1
   - kraj user2
   - typ operacji (blik, przelew, przelew natychmiastowy)
   - waluta
   - ilosc kasy
   - godzina
   
- fraud result
  - id
  - risk score
  - status




### Ogolny przepływ
   1. Bank 
   2. wysyła Transaction
   3. FastAPI zapisuje Transaction 
   4. Kafka dostaje event
   5. Worker analizuje
   6. powstaje FraudResult
   7. Bank może pobrać wynik

### endpointy
### GET
- transactions:
   - GET/transations daje wszystkie dotychczasowe tranzakcje, (danego banku)
   - GET/transations/{id} zwraca pojedyńczą tranzakcje
   - GET/transations/fraud zwraca tranzakjce zaznaczone jako podejrzane

- statisticts
    - GET/statisticts pogląd na wszystkie statystyki
    - GET/statisticts/{jakis filtr/ poszczegolna statystyka}

### POST
- transations
  - POST/transations wstawia nową tranzakcje
