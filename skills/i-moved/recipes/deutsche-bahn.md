---
name: Deutsche Bahn
country: DE
domains: bahn.de
start_url: https://www.bahn.de/
source_url: https://www.bahn.de/faq/pk/service/kundenkonto
evidence: read
source_checked: 2026-12-22
last_tested: 2026-12-22
---

## Before you start

- Ask whether the user has a BahnCard or a subscription such as the Deutschlandticket. The help page covers the DB Kundenkonto and does not say whether those are updated too.

## Steps

1. Choose the profile icon at the top right, then "Kundenkonto verwalten". In a narrow window the icon has no text.
2. Open "Persönliche Daten" if it is not already open.
3. In the section "Adressen", next to "Adresse", choose "Ändern".
4. Fill in "Straße und Hausnummer", "PLZ" and "Ort". Use "Adresszusatz" for a c/o or flat number, and check "Land".
5. Ask the user, then choose "Speichern". To leave without saving, choose "Abbrechen".

## Check it worked

The site shows "Ihre Adresse wurde erfolgreich geändert." It shows this even when nothing changed, so always reload "Persönliche Daten" and read the address back. If the user has a BahnCard or subscription, look at the address shown there too, or list it under "You need to act".

## Watch out

- Tested on 2026-12-22 by filling in a different address without saving, and by saving the stored address unchanged. Saving a different address is untested, so the site may still reject one at that point.
- The form has no start date, so assume the change applies at once.
- The page says changes are passed on to connected digital services. Tell the user before saving.
- "Lieferadresse" and "Rechnungsadresse" are separate entries. Ask whether they should change too.
- "Konto löschen" is at the bottom of the same section. Never choose it.
