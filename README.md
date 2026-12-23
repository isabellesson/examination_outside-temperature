# Outside Temperature API

## Beskrivning
Detta projekt är ett REST API utvecklat i Python med FastAPI för hantering av utomhustemperaturmätningar. API:et tar emot, validerar och sparar temperaturdata samt möjliggör hämtning av både den senaste mätningen och samtliga sparade mätningar.

API:et är en del av en lösning där ClimateRelay skickar temperaturmätningar till API:et via HTTP POST-anrop.

## Ansvarsområde
Mitt ansvarsområde i projektet har varit utomhustemperatur (Outside Temperature).

## Installation

1. Klona repot från GitHub.
2. Öppna projektmappen i terminalen.
3. Skapa en virtuell miljö:

```bash
python -m venv .venv
```

4. Aktivera den virtuella miljön i Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

5. Installera projektets beroenden:

```bash
pip install -r requirements.txt
```

## Starta applikationen

Starta API:et med följande kommando från projektmappen:

```bash
uvicorn main:app --reload
```

API:et startas lokalt på:

`http://127.0.0.1:8000`

## Endpoints

| HTTP-metod | Endpoint | Beskrivning |
|---|---|---|
| POST | `/outside-temperature` | Tar emot och sparar en ny temperaturmätning. |
| GET | `/outside-temperature/latest` | Hämtar den senaste temperaturmätningen. |
| GET | `/outside-temperature` | Hämtar alla sparade temperaturmätningar. |

### Exempel på användning

ClimateRelay kan användas för att skicka temperaturdata till API:et:

```powershell
.\ClimateRelay.exe -type outside-temp -url http://127.0.0.1:8000/outside-temperature
```

## Tester

API:ets funktionalitet har testats manuellt med Postman genom att skicka HTTP-anrop till de olika endpoints som implementerats.

Följande scenarier har testats:

- POST med giltig temperaturdata.
- POST med ogiltig eller ofullständig data.
- GET för att hämta den senaste temperaturmätningen.
- GET för att hämta samtliga temperaturmätningar.
- GET när databasen är tom.
- Kontroll av HTTP-statuskoder och felhantering vid ogiltiga anrop.

## Användning av AI

AI har även använts som bollplank vid felsökning, kodgranskning, dokumentation och tester. 
Jag har själv granskat och anpassat förslagen utifrån uppgiftens krav och min förståelse av koden.
