FULL BUCKET V1.45 — BACKUP COVERAGE & SITE HEALTH

The complete JSON backup now includes flight logs and the six customizable
dashboard progress-box selections, in addition to collections, items, visits,
and My Plans. Restoring a newer backup restores all included sections.
Older V1 backups remain supported; sections that are not present in an older
backup are left unchanged.

The service worker now limits cache cleanup to Full Bucket caches, avoids
intercepting third-party requests, and no longer substitutes the Home page
when an offline image, script, or other resource is missing. Core app assets
needed for the opening screen and installed app icons are included in the
offline cache.

Map library versions are pinned. Unused preview/test pages were removed.
A GitHub Actions health check now checks production-page JavaScript syntax,
duplicate HTML IDs, local asset references, backup coverage, and offline
cache safety on updates to the main branch.

No existing travel records or user-created collections are intentionally
changed by this maintenance update.

FULL BUCKET V1.44 — CLEANER COLLECTIONS VIEW

This release removes the Recent Visits section from the main screen to create a cleaner, more focused layout. Visit records remain available within each item’s collapsible visit history, and all visit dates, ratings, and notes are preserved. No stored personal data or database structure is changed.

All V1.43 features and saved records are preserved.

FULL BUCKET V1.43 — PHONE LAYOUT FIX

This release removes the separate Quick-add field so there is one consistent way to add items. The + Add item button now opens the item form with the selected collection explicitly attached to the form. Saving validates the collection and item name, preserves optional notes, prevents duplicates, and displays a clear message if a save fails. Editing existing items uses the same form.

No existing collections, items, visits, ratings, notes, or saved settings are deleted or changed by this update. The app continues to store data locally on this device.

FULL BUCKET V1.41 — RETURN TO TOP

This release adds a floating Return to top arrow in the bottom-right corner. It appears after you scroll down the page and smoothly takes you back to the top when tapped. It stays out of the way near the top of the page and is positioned to account for phone safe-area spacing. This is a navigation-only change; no collections, items, visits, ratings, notes, or saved settings are changed.

All existing V1.40 features and saved records are preserved.

FULL BUCKET V1.40 — AT-A-GLANCE VISIT SUMMARIES

This release adds a compact summary beneath each item name showing its most recent recorded visit date and latest recorded rating. Items without a dated visit show whether they are marked visited or not yet visited. The summary is informational only; it does not change visit records, ratings, notes, or visited status. Visit history remains collapsed by default and can still be expanded for editing or deleting individual records.

All existing V1.39 features and saved records are preserved.

FULL BUCKET V1.37 — DUPLICATE ITEM PROTECTION

This release prevents duplicate item names within the same collection when using the regular Add item editor, editing/renaming an item, or using Quick-add. Matching ignores capitalization and leading/trailing spaces. When editing an existing item, that item is excluded from the duplicate check, so saving it without changing its name remains valid. Existing duplicate records are not automatically changed or deleted. No database schema or stored personal data is changed.

All existing V1.36.2 features and records are preserved.

FULL BUCKET V1.31

NEW IN V1.31
- Added a search field above My Collections so you can quickly find a collection by name. The filter updates as you type and does not change or delete any collection data.
- Retains the V1.30 custom collection rename/delete controls, six dashboard progress boxes, recent visit collapse control, and all existing catalogs.

FULL BUCKET V1.30 — CUSTOM COLLECTION MANAGEMENT

WHAT'S NEW
The header eyebrow now reads “A lifetime in the making”.

Custom collections can now be renamed or deleted from the selected collection view. These controls appear only for user-created collections; built-in reference collections remain protected. Renaming preserves the collection ID and all associated items, visit records, ratings, and notes. Deleting a custom collection asks for confirmation and deletes its items and visit history as well. Any dashboard progress box assigned to that collection is cleared. Consider downloading a JSON backup before deleting a collection.

The six customizable dashboard boxes, existing tagline, local-only storage, and all other features remain in place. No cloud services or photo storage were added.

FULL BUCKET V1.29 — SIX DASHBOARD BOXES & NEW TAGLINE

WHAT'S NEW
The dashboard now has six customizable collection progress boxes instead of five. Existing selections in the original five boxes are preserved; the sixth box starts empty and can be configured independently. The desktop dashboard uses six columns for a balanced row, while the phone layout continues to use two columns. The header tagline is now “Empty your bucket list before you kick it.”

No collection, item, visit, rating, note, or other personal record is changed.

FULL BUCKET V1.27 — RECENT VISITS

WHAT'S NEW
A compact “Recent visits” section appears below Search all collections. It shows the five most recent saved visit records, including the item, collection, date, and optional rating. Selecting a recent visit opens its item in the correct collection. The section uses existing visit records only; it does not create a yearly recap or change stored data. When there are no visits yet, a brief helpful message is shown.

Existing collections, items, visits, ratings, notes, and local-only storage are preserved.

FULL BUCKET V1.25

VISIT HISTORY IMPROVEMENTS
Each saved visit record can now be edited or deleted individually from the item
card. Editing preserves the visit record ID and changes only its date, rating,
and notes. Deleting a visit removes only that visit record; it does not change
the item's separate visited checkbox/status. This makes it easier to correct a
date or rating without deleting and recreating the entire item or its other visits.

FULL BUCKET V1.24 — SEARCH ALL COLLECTIONS

WHAT’S NEW
A new search box above the collections lets you search item names, notes, and collection names across the entire app. Results identify the collection and visited status. Selecting a result opens that collection and filters its list to the selected item. Search works with built-in and custom collections and does not change or upload personal data.

FULL BUCKET V1.23 — CUSTOM COLLECTIONS

WHAT'S NEW
The “+ New collection” feature is now handled directly by the main form workflow. You can create your own collection by entering a name; the new collection is selected automatically so you can immediately add your own items. Collection names are checked without regard to capitalization to prevent accidental duplicates. Custom collections and their items use the same checkboxes, repeat visit history, ratings, notes, progress tracking, CSV export, and JSON backup/restore as built-in collections.

Existing collections and personal records are preserved. All data remains stored locally on this device.

WHAT'S NEW IN V1.22

A new “U.S. Territories” collection includes the five permanently inhabited U.S. territories: American Samoa, Guam, Northern Mariana Islands, Puerto Rico, and U.S. Virgin Islands. The list is bundled locally and works offline. Washington, DC is added to the existing “U.S. States” collection at the user's request, with the note “Federal District” to distinguish it from the 50 states. DC is not technically a state or a U.S. territory. The Update catalogs button adds missing entries without duplicating existing ones. Existing personal entries, notes, visited status, ratings, and visit history are preserved. Existing installations receive the collection and entries the next time Update catalogs is used.

WHAT'S NEW IN V1.21

A new “Continents” collection is included with the seven-continent model: Africa, Antarctica, Asia, Europe, North America, South America, and Australia/Oceania. The list is bundled locally and works offline. The Update catalogs button adds any missing continents without duplicating existing entries. Existing personal entries, notes, visited status, ratings, and visit history are preserved. Existing V1.20 installations will receive the new collection and its seven starter entries the next time Update catalogs is used.

WHAT'S NEW IN V1.20
The collection previously named “Cities” is now “U.S. State Capitals.” The catalog includes all 50 U.S. state capitals, with the two-letter state postal abbreviation in each entry’s notes (for example, Jefferson City has “MO”). The catalog is bundled locally and works offline.

When updating an existing V1.20 installation, the existing Cities collection is renamed in place, preserving its collection identity and any existing records; the 50 capitals are then added without duplicates. Existing personal entries are not deleted. If you had already added non-capital cities to that collection, they remain there and can be removed manually if desired.

FULL BUCKET V1.22 — U.S. TERRITORIES, WASHINGTON DC, CONTINENTS & U.S. STATE CAPITALS

WHAT'S NEW
The central “Update catalogs” button now also checks the U.S. States collection
and adds any missing states from a built-in reference list of all 50 U.S. states.
Each state includes only its two-letter postal abbreviation in the item notes (for example, Kansas shows “KS”). Existing catalog-generated notes in the older “State abbreviation: KS” format are converted to “KS” on the next catalog update. User-written notes are not overwritten.
This state check is local and works without an internet connection.

The same updater checks the Canadian Provinces & Territories collection and
adds all 10 provinces and 3 territories. Notes contain only the Canada Post
two-letter abbreviation (for example, Alberta shows “AB”).

The updater now also fills the Countries collection with a standard list of 195
countries: the 193 UN member states plus the Holy See (Vatican City) and the
State of Palestine. Territories and dependencies are not included as countries.
The country list is bundled locally and works offline. Existing entries are
matched using common alternate country names to avoid duplicate additions;
existing names, notes, visits, and ratings are preserved.

The same button continues to refresh the two NPS collections from the Park Atlas
CSV when online. It adds missing National Parks only when the designation is
exactly “National Park”; all other NPS designations go to Other NPS Sites. It
also corrects prior misclassifications and combines National Park name duplicates
that differ only by punctuation or accents (such as Hawai'i / Hawaiʻi).

DATA SAFETY
The updater only adds missing catalog entries, reclassifies qualifying NPS items,
and merges duplicate National Park records. It preserves visited status, ratings,
notes, and visit history. It does not intentionally delete personal records.
All personal data remains in local IndexedDB on this device. Download a JSON
backup before installing an update.

NPS SOURCE
The connected NPS reference is Park Atlas Open Data, an independent compilation
derived from public NPS-related sources, not an official NPS product:
https://theparkatlas.com/data/parks/
CSV: https://raw.githubusercontent.com/kirkwood-justin/park-atlas-data/main/parks.csv

The U.S. States list is a fixed 50-state reference bundled with the app; it does
not include Washington, D.C. or U.S. territories because this collection is
“U.S. States.”

All prior Full Bucket features are retained, including repeat visit history,
latest-rating sorting, collection progress, CSV import/export, and JSON
backup/restore. Storage remains local-only; no cloud database, account, photo
storage, or paid service is required for core use.

GLOBAL AIRPORTS (V1.17)
The central Update catalogs button now refreshes the Global Airports collection
from the OurAirports public-domain CSV data. It imports large and medium airports
that currently have scheduled service and an IATA code, with city, country, IATA,
and ICAO details stored in the item notes/metadata. This intentionally excludes
small airfields, heliports, seaplane bases, and airports without scheduled service
or an IATA code. It is a practical traveler-focused catalog, not a complete list
of every aerodrome and not an official aviation navigation source.

OurAirports publishes its airport data as a nightly updated CSV and releases it
to the public domain, with no guarantee of accuracy or fitness for use:
https://ourairports.com/data/
Data dictionary: https://ourairports.com/help/data-dictionary.html
Airport CSV: https://davidmegginson.github.io/ourairports-data/airports.csv
Country-name CSV: https://davidmegginson.github.io/ourairports-data/countries.csv

Airport updates require an internet connection. The resulting airport records
are saved locally on this device and remain available offline. Existing airport
items are matched by source identifier, IATA code, or normalized name; existing
records and visit histories are not overwritten or deleted.


GLOBAL MONUMENTS (V1.18)
The central Update catalogs button now fills the Global Monuments collection from a
built-in curated starter catalog of famous monuments, landmarks, historic sites,
memorials, and notable structures around the world. Each new entry includes a
short city/region and country note where applicable. The catalog is bundled in
the app and works offline.

The starter catalog is intentionally selective rather than exhaustive. It includes
well-known places across the Americas, Europe, Africa, Asia, and Oceania. It is
not an official UNESCO or national heritage inventory. Existing entries are
matched by normalized name to avoid duplicates; existing names, notes, visited
status, ratings, and visit history are preserved. Add any additional monuments
you want using the normal Add item feature.

The catalog update also continues to refresh Global Airports and NPS sites when
online and fill the built-in U.S. States, Canadian Provinces & Territories, and
Countries lists offline.


BALLPARKS & ARENAS (V1.20)
The built-in catalog now includes stadiums and arenas associated with all five
major North American leagues: MLB, MLS, NHL, NBA, and NFL. It covers current
venues and a curated historical set of former venues used from approximately
1980 onward (some included buildings opened earlier). Shared physical buildings
are represented once, with league and team affiliations combined. The entry notes
include city/region/country, leagues, associated teams, opening year, latest
known league-use year, and current/former status.

The catalog is bundled with the app and works offline. The Update catalogs button
adds missing venues and refreshes metadata for entries previously created by this
catalog. Existing personal entries are not overwritten unless they were generated
by this catalog; visit status, ratings, notes, and visit history are preserved.
The historical list is a curated reference, not an official consolidated archive
of every temporary, playoff, neutral-site, or one-off venue ever used by each league.
League affiliations and current venue names can change; use the league/team
references below when validating a specific venue.

REFERENCE SOURCES (checked December 2026)
MLB current team ballparks: https://www.mlb.com/team
MLB former stadiums: https://en.wikipedia.org/wiki/List_of_former_Major_League_Baseball_stadiums
NBA current arenas: https://www.nba.com/news/all-30-nba-arenas-by-team
NBA arena history: https://en.wikipedia.org/wiki/List_of_NBA_arenas
NHL arena history: https://www.hockey-reference.com/arenas/
NFL stadium history: https://www.pro-football-reference.com/stadiums/index.htm
MLS venue reference: https://images.mlssoccer.com/image/private/fl_attachment/mls/lcq7kwlyhdgd4qnpfnqy.pdf
Cross-league venue overview: https://stadiumcapacities.com/usa/



V1.26 change: Moved the catalog status / last-checked line from the main toolbar to the bottom of the app footer, below the backup controls. Catalog status remains available but no longer takes up space during normal use.


V1.28 change: The Recent Visits panel starts collapsed whenever the app is opened. Use the Show / Hide control to expand or collapse the five most recent visit records. The choice resets to collapsed on a fresh app load. This is a display-only change and does not alter visit data.


VERSION 1.32 - QUICK-ADD ITEMS
- Added an inline quick-add field at the top of each selected collection.
- Type an item name and press Add (or Enter) to save immediately without opening the editor.
- Duplicate item names within the same collection are prevented.
- The existing Add item editor remains available for adding optional notes.
- No existing collections, items, visit records, ratings, or notes are removed or changed.


VERSION 1.33 - MOBILE VISIT ENTRY
- On phones, the Record a visit form now opens as a bottom sheet with larger, easier-to-reach Save and Cancel buttons.
- The form keeps its title and actions visible while scrolling.
- New visit dates now default to the device's local calendar date, avoiding UTC timezone date shifts.
- Added a reminder that repeat visits are supported and ratings/notes are optional.
- Existing collections, items, visits, ratings, and notes are unchanged.


VERSION 1.35 - COLLECTION PROGRESS AT A GLANCE
- Added a small progress bar beneath each collection name in My Collections.
- The existing visited / total count remains visible.
- Bars update as items are marked visited and make it easier to compare progress across collections.
- The progress indicator is display-only; no collection or visit data is changed.


VERSION 1.36 - COLLECTION SORTING
- Added an optional sort control to My Collections.
- Choices: Original order (default), Name A to Z, Most complete, and Least complete.
- Progress sorting uses visited items divided by total items; empty collections sort as 0%.
- Sorting only changes the display order. It does not change collection records or dashboard selections.


VERSION 1.36.2 - COLLECTION SORT STARTUP FIX
- Fixed a remaining undefined-variable reference in the My Collections accessibility label.
- Collection sorting and progress bars now use the same per-collection summary values.
- No database schema or saved user data changes.


VERSION 1.37 - DUPLICATE ITEM PROTECTION
- Added one shared duplicate-name check for the Add item editor, Edit item screen, and Quick-add field.
- Duplicate checks are limited to the same collection and ignore capitalization and extra spaces at the beginning/end.
- Editing an item does not flag that same item as a duplicate.
- Existing records are not automatically renamed, merged, or deleted.


Version 1.38
- Added Last visited (newest) and Last visited (oldest) item sorting within collections. Items without a recorded visit remain at the bottom. Sorting uses the most recent visit date and does not change visit history or records.


Version 1.39
- Visit histories under each item now start collapsed behind a Show visit history (count) control.
- Expanding an item's history still provides the existing visit details and Edit/Delete controls.
- This is a display-only change; no database schema or saved visit records are changed.


V1.43 — PHONE LAYOUT FIX
- Fixed a missing CSS class selector that prevented the collections workspace from switching to a single-column layout on phones.
- On narrow screens, My Collections and the selected collection now stack vertically instead of appearing side by side.
- Added grid min-width safeguards to prevent the workspace columns from forcing horizontal overflow.
- No collection, item, visit, rating, or note data is changed.


Version 1.45
- Added a Hide list / Show list control to the My Collections panel so it can be collapsed when you want more room for the selected collection. The list starts expanded each time the app opens. This is a display-only change and does not affect saved data.


Version 1.46
- The My Collections panel now remembers whether it was hidden or expanded, so the app reopens in the layout you last chose.
- The preference is stored separately in this browser and does not change collections, items, visits, ratings, or notes.
- If browser storage is unavailable for this preference, the app safely falls back to the expanded list.
