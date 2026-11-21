# Study Tracker: Changelog

## v1: Initial tracker
- Structy: completed-items counter per module (19 modules, 250 items)
- React Formula: tick-off checkboxes per module (15 modules, 2,611 min)
- Status badge (Ahead / On track / Behind) with the gap to plan
- Target-by-today vs. actual, with a progress bar and a "should be here" marker
- Daily amount needed from now to hit the finish date
- Structy cumulative item counts at module ends
- Progress saved in the browser (localStorage)
- Light and dark mode

## v2: Editable dates
- "Dates" card: start date, plus target end and deadline for each course
- Dates are locked until you press **Edit dates**
- Validation: start < target end < deadline, all dates required
- **Save** is disabled while there are errors and asks for confirmation
- **Cancel** discards changes
- Dates saved in the browser; targets and daily pace recalculate on save

## v3: Backup
- "Backup" card with **Export** and **Import**
- Export saves progress and dates to a JSON file (confirmation on each save)
- Import checks the file's structure and asks for confirmation before replacing data
- Uses the platform's downloads capability; automatic writing to a local file is not possible from a published page