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
   <!-- - id
   - from (user1)
   - to (user2)
   - kraj user1
   - kraj user2
   - typ operacji (blik, przelew, przelew natychmiastowy)
   - waluta
   - ilosc kasy
   - godzina -->
   
   TransactionID: Unique alphanumeric identifier for each transaction.
   AccountID: Unique identifier for each account, with multiple transactions per account.
   TransactionAmount: Monetary value of each transaction, ranging from small everyday expenses to larger purchases.
   TransactionDate: Timestamp of each transaction, capturing date and time.
   TransactionType: Categorical field indicating 'Credit' or 'Debit' transactions.
   Location: Geographic location of the transaction, represented by U.S. city names.
   DeviceID: Alphanumeric identifier for devices used to perform the transaction.
   IP Address: IPv4 address associated with the transaction, with occasional changes for some accounts.
   MerchantID: Unique identifier for merchants, showing preferred and outlier merchants for each account.
   AccountBalance: Balance in the account post-transaction, with logical correlations based on transaction type and amount.
   PreviousTransactionDate: Timestamp of the last transaction for the account, aiding in calculating transaction frequency.
   Channel: Channel through which the transaction was performed (e.g., Online, ATM, Branch).
   CustomerAge: Age of the account holder, with logical groupings based on occupation.
   CustomerOccupation: Occupation of the account holder (e.g., Doctor, Engineer, Student, Retired), reflecting income patterns.
   TransactionDuration: Duration of the transaction in seconds, varying by transaction type.
   LoginAttempts: Number of login attempts before the transaction, with higher values indicating potential anomalies.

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



app/
└── models/
    ├── bank.py
    ├── transaction.py
    └── fraud_result.py

┌───────────────┐
│     Bank      │
│               │
│ bank_id       │
└───────┬───────┘
        │
        │ 1:N
        ▼
┌───────────────┐
│ Transaction   │
│               │
│ transaction_id│
│ bank_id       │◄──── ForeignKey
└───────┬───────┘
        │
        │ 1:1
        ▼
┌───────────────┐
│ FraudResult   │
│               │
│ fraud_result  │
│ transaction_id│◄──── ForeignKey + UNIQUE
└───────────────┘



bank wysyla tranzakcje
POST/transaction


   AccountID: Unique identifier for each account, with multiple transactions per account.
   TransactionAmount: Monetary value of each transaction, ranging from small everyday expenses to larger purchases.
   TransactionDate: Timestamp of each transaction, capturing date and time.
   TransactionType: Categorical field indicating 'Credit' or 'Debit' transactions.
   Location: Geographic location of the transaction, represented by U.S. city names.
   DeviceID: Alphanumeric identifier for devices used to perform the transaction.
   IP Address: IPv4 address associated with the transaction, with occasional changes for some accounts.
   MerchantID: Unique identifier for merchants, showing preferred and outlier merchants for each account.
   AccountBalance: Balance in the account post-transaction, with logical correlations based on transaction type and amount.
   PreviousTransactionDate: Timestamp of the last transaction for the account, aiding in calculating transaction frequency.
   Channel: Channel through which the transaction was performed (e.g., Online, ATM, Branch).
   CustomerAge: Age of the account holder, with logical groupings based on occupation.
   CustomerOccupation: Occupation of the account holder (e.g., Doctor, Engineer, Student, Retired), reflecting income patterns.
   TransactionDuration: Duration of the transaction in seconds, varying by transaction type.
   LoginAttempts: Number of login attempts before the transaction, with higher values indicating potential anomalies.
