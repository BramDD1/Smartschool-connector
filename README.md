# Smartschool-connector voor Claude

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/BramDD1/Smartschool-connector)

Deze repo zet de open-source server [Smartschool-MCP](https://github.com/MauroDruwel/Smartschool-MCP)
gratis online op [Render](https://render.com), zodat je Smartschool (dbz.smartschool.be) als eigen
connector in Claude kunt gebruiken. Alles hieronder kan op een iPad in Safari.

Er staat geen wachtwoord in deze repo. Je gebruikersnaam en wachtwoord vul je alleen in bij Render.

## Stappenplan (iPad, Safari)

1. **Op de knop tikken.** Tik hierboven op **Deploy to Render**. Heb je nog geen Render-account,
   kies dan **Sign up with GitHub** en geef Render toegang tot je GitHub-account.
2. **Gegevens invullen en deployen.** Render toont de Blueprint met de service
   `smartschool-dbz-bram`. Vul in:
   - `SMARTSCHOOL_USERNAME`: je Smartschool-gebruikersnaam
   - `SMARTSCHOOL_PASSWORD`: je Smartschool-wachtwoord
   - `SMARTSCHOOL_MFA`: je geboortedatum als `JJJJ-MM-DD` (bv. `2009-03-04`). Smartschool vraagt
     die bij inloggen vanaf een nieuwe plek, zoals de server van Render.

   Tik daarna op **Deploy Blueprint** (of **Apply**). Er wordt geen betaalkaart gevraagd voor het gratis plan.
3. **Wachten tot "Live".** Open in het Render-dashboard de service `smartschool-dbz-bram`.
   De eerste build duurt een paar minuten. Wacht tot bovenaan de status **Live** staat.
4. **MCP_API_KEY kopiëren.** Ga in de service naar **Environment**. Zoek `MCP_API_KEY`,
   maak de waarde zichtbaar (oog-icoon) en kopieer ze. Dit is de sleutel voor Claude.
   Deel ze met niemand.
5. **Het adres testen.** Bovenaan de service staat het adres, bv.
   `https://smartschool-dbz-bram.onrender.com` (neem het exacte adres over dat Render toont;
   soms staat er een extra stukje achter de naam). Open in Safari dat adres met `/mcp` erachter,
   bv. `https://smartschool-dbz-bram.onrender.com/mcp`.
   Zie je een foutmelding zoals `{"error": "Unauthorized"}`, dan **draait de server**: dat is goed,
   want Safari stuurt geen sleutel mee.
6. **Oude connector verwijderen.** Ga naar [claude.ai/customize/connectors](https://claude.ai/customize/connectors),
   tik op de oude connector **Smartschool** en kies **Remove** / **Verwijderen**.
7. **Nieuwe connector toevoegen.** Op dezelfde pagina: **+ Add** → **Add custom connector**
   (Nederlands: **Voeg aangepaste connector toe**).
   - Naam: `Smartschool`
   - URL: `https://<servicenaam>.onrender.com/mcp` (het adres uit stap 5, mét `/mcp`)
   - Authenticatie: **Zonder inloggen**. De gele waarschuwing dat inloggen vereist is, mag je negeren.
   - Aanvraagheaders: tik op **+ Voeg header toe**
     - Naam: `X-API-Key`
     - Waarde: alleen de `MCP_API_KEY` uit stap 4 (zonder `Bearer` ervoor)

   Tik op **Voeg toe**. Gebruik niet de headernaam `Authorization`: die weigert Claude
   met de melding "invalid authorization".
8. **Connector aanzetten in een chat.** Open de Claude-app, start een nieuwe chat, tik op
   **+** → **Connectors** en zet **Smartschool** aan.

## Goed om te weten: de gratis server slaapt

Een gratis Render-server valt **na 15 minuten zonder gebruik in slaap**. De eerste vraag daarna
maakt hem wakker; dat duurt **ongeveer 1 minuut**. Krijg je dan een fout of time-out,
wacht even en stel je vraag opnieuw. Wie wil, kan de server wekken door eerst het adres uit
stap 5 in Safari te openen.

## Voorbeeldvragen

1. "Wat staat er deze week in mijn Smartschool-planner?"
2. "Welke toetsen en examens heb ik de komende twee weken? Zet ze per vak op een rij."
3. "Welke taken moet ik nog indienen, en wanneer is de deadline?"
4. "Toon de documenten van het vak wiskunde en vat het nieuwste document samen."
5. "Maak een studieplanning voor mijn toetsen van volgende week, op basis van mijn planner."

## Problemen en oplossingen

| Probleem | Oplossing |
|---|---|
| Build mislukt op Render | Kijk bij **Logs**. Controleer dat `PYTHON_VERSION` op `3.12.8` staat (bij **Environment**) en tik op **Manual Deploy** → **Deploy latest commit**. |
| Safari laadt lang of geeft time-out | De server slaapt. Wacht ongeveer 1 minuut en vernieuw de pagina. |
| Claude zegt dat de connector niet bereikbaar is | Open eerst het adres in Safari (server wekken) en probeer opnieuw. Controleer dat de URL eindigt op `/mcp`. |
| "invalid authorization" bij **Voeg toe** | Je gebruikte de headernaam `Authorization`. Gebruik `X-API-Key` met alleen de sleutel als waarde. |
| `Unauthorized` in Claude | De sleutel klopt niet. Kopieer `MCP_API_KEY` opnieuw en pas de connector aan, of verwijder hem en voeg hem opnieuw toe. |
| Claude zegt dat inloggen bij Smartschool mislukt | Controleer `SMARTSCHOOL_USERNAME` en `SMARTSCHOOL_PASSWORD` bij **Environment**, sla op en wacht op een nieuwe deploy. |
| Logs tonen `rejected the account verification` | `SMARTSCHOOL_MFA` klopt niet. Zet je geboortedatum als `JJJJ-MM-DD` bij **Environment** en kies **Save, rebuild, and deploy**. |
| Logs tonen `rejected the password` | Gebruikersnaam of wachtwoord klopt niet. Pas ze aan bij **Environment**. |
| Nieuw Smartschool-wachtwoord | Pas `SMARTSCHOOL_PASSWORD` aan bij **Environment** en sla op. De connector in Claude hoeft niet te veranderen. |
| Je wilt de sleutel vervangen | Wijzig `MCP_API_KEY` bij **Environment** en zet dezelfde nieuwe waarde in de connector in Claude. |

## Technische details

- `render.yaml` installeert Smartschool-MCP op een vaste commit van de GitHub-broncode in plaats
  van PyPI-versie 0.3.0, omdat 0.3.0 de tool `get_course_documents` (vakdocumenten) nog niet heeft.
- `SMARTSCHOOL_MFA` is je geboortedatum. De server vult die alleen in als Smartschool erom vraagt.
- De server is beveiligd met `MCP_API_KEY`. Zonder die sleutel geeft `/mcp` `401 Unauthorized`.
- `start.py` start de gewone server, maar zet een header `X-API-Key: <sleutel>` om naar
  `Authorization: Bearer <sleutel>`, omdat Claude zelf geen `Authorization`-header laat instellen.
  De sleutel wordt daarna door de server zelf gecontroleerd.
