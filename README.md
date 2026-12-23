# AI TRADING PRO — Android starter

This is the first Android UI shell for the AI TRADING PRO project.

## Current state
- Binance-inspired dark dashboard layout
- Uzbek/English text helper (currently defaults to Uzbek)
- Demo-only labels and placeholder market prices
- No real orders, no API keys, no wallet custody

## Build APK
Buildozer is most reliably run on Linux (Ubuntu). It is not a one-tap APK builder inside Pydroid.

1. Install Buildozer and Android build dependencies on Ubuntu.
2. In this folder run:
   `buildozer android debug`
3. The APK will be placed in `bin/`.

## Next integration work
- Add language selector and real navigation screens
- Connect public Binance market-data endpoints
- Integrate the existing strategy/agent Python source files
- Add persistent paper-trading balance, positions, and trade history
- Keep live trading disabled until separately reviewed and explicitly enabled

## Important
The uploaded archive contained compiled `.pyc` modules, not the editable `.py` source files. The existing bot cannot be safely integrated from those compiled files alone. Export and share the original `.py` project folder when available.
