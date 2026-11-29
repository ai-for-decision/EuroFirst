# Europe 2027 Trip Plan

An interactive planner for a first trip to Europe from Bangalore or Mumbai.

**Open it:** https://ai-for-decision.github.io/EuroFirst/

## What's inside

Pick a month, trip length, spending style and budget in **Plan settings** at the top. Every page updates to match.

1. **Month**: the trip shown in all 12 months (fit score, weather, daylight after 10:30, cost)
2. **Trips**: 8 ready trips at 10, 14 or 18 nights, each with a day-by-day itinerary
3. **Build your own**: add cities and change nights; it suggests the fastest or cheapest order
4. **Cities**: 35 places with must-dos, offbeat spots and a special experience each
5. **Veg food**: egg-free must-try dishes per city, phrase cards, where egg hides
6. **Transport & luggage**: flights, trains, passes, and luggage rules for trains, buses and low-cost flights
7. **Budget**: every trip × style against your budget range, with and without hotel points
8. **Visa**: which consulate, jurisdiction, refusal rates, EES
9. **Money & points**: savings vs investments, Accor and Marriott strategy
10. **Timeline & checklist**: to-dos for your departure month, packing list, document checklist

Settings and checklist ticks are saved in your browser only (localStorage).

## Updating

Edit `src/planner.html`, then run:

```bash
python3 build.py
```

Commit and push. GitHub Pages republishes in about a minute.

Prices, weather and opening times are typical values, not live quotes. Check operators' sites before you pay.
