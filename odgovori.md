## Zadatak 7
### A
    A1. prodavnica sa najvećim prihodom i iznos:
    - Market Plus Online, 4 410 648.94 din.

    A2. broj akcija u sporom kodu:   12
    A3. broj akcija u vašem kodu:    1
    A4. šta je bilo sporo i šta ste promenili: 
    - pravljenje liste sa tuple-ovima za nešto što se može jednostavnije odraditi u spark-u,
     kao i collect() u petlji koja se izvršava onoliko
     puta koliko ima prodavnica

    - grupisao sam po prodavnici, sabrao iznose i poredao ih, u sparku

### B
    B1. broj računa preko 10.000: 340
    B2. broj akcija u sporom kodu:  1
    B3. broj akcija u vašem kodu:   1
    B4. šta je bilo sporo i šta ste promenili:
    - kod koristi python listu da sačuva podatke, 
     prolazi kroz tu listu i zatim pravi rečnik sa torkama.
     Što veća količina podataka, to će taj proces duže trajati.

    - grupisao sam po računima, sabrao iznose i i prebrojao nakon filterisanja

### C
    C1. kategorija sa najvećim prihodom, iznos i udeo: kozmetika, 4588879.35 din, 15.53%
    C2. broj akcija u sporom kodu:  3
    C3. broj akcija u vašem kodu:   2
    C4. šta je bilo sporo i šta ste promenili:
    - bespotrebna akcija prizivanja brojanja redova

### D
| Datum | Proizvod | Iznos |
|---|---|---:|
| 2024-03-01 | Maramice 100 kom | 246 |
| 2024-03-02 | Maramice 100 kom | 305 |
| 2024-03-03 | Pršuta 100g | 281 |
| 2024-03-04 | Paprika 1kg | 208 |
| 2024-03-05 | Četkica za zube | 218 |
| 2024-03-06 | Kroasan | 199 |

   
    D2. broj akcija u sporom kodu:  13
    D3. broj akcija u vašem kodu:   1
    D4. šta je bilo sporo i šta ste promenili:
    - za koliko dana pravimo analizu, toliko akcija ćemo imati u prvoj petlji
     i onda u drugoj isto, plus prvi collect()

### E
    E1. prosečan račun sa karticom: 4526.82
    E2. prosečan račun bez kartice: 4560.3
    E3. prodavnica i tip kupca sa najvećim prosečnim računom, i iznos:
    - Najveći prosečan račun je u Market Plus Medijana bez kartice 5413.9 
    E4. broj akcija u sporom kodu:  6
    E5. broj akcija u vašem kodu:   4
    E6. šta je bilo sporo i šta ste promenili:
    - bespotrebno brojanje koliko ima računa po tipu,
     kao i ukupno, a to nije tražena informacija
    - UDF nije bio neophodan, moglo je da se reši problem pomoću spark funkcije