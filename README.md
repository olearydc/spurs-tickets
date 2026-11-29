# Spurs spare tickets

A simple page showing which Spurs home games our two season tickets are free for.

Live page: https://olearydc.github.io/spurs-tickets/

## Updating it

All the game details live in `games.json`. Two ways to change it:

1. Open the live page, press **Edit** at the very bottom, make your changes, then press **Copy and open GitHub**. Select everything in the file, paste, and press **Commit changes**.
2. Or edit `games.json` on GitHub directly. Each game has a status in `st`: `ours`, `av` (available), `gone` (taken) or `ex` (listed on the Ticket Exchange). `n` is how many tickets are free (1 or 2).

The page updates about a minute after a commit.

## Kick-off times

Every Monday morning, a small job (`.github/workflows/update-fixtures.yml`) checks the club's fixture list and updates any home game whose date or time has moved. It never changes statuses or notes. You can also run it by hand from the **Actions** tab: choose "Update kick-off times" and press **Run workflow**.
