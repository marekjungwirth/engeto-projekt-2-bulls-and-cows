# Projekt 2: Bulls & Cows

Tento projekt je implementací klasické logické hry Bulls and Cows (Býci a krávy) v Pythonu, hratelné přímo v terminálu.

## Pravidla hry
Počítač na začátku vygeneruje náhodné 4místné tajné číslo. Pro toto číslo platí:
* Obsahuje pouze unikátní číslice (žádná se neopakuje).
* Nezačíná nulou.

Úkolem hráče je toto číslo uhodnout s co nejmenším počtem pokusů. Po každém tipu program hráči odpoví pomocí "bulls" a "cows":
* **Bull (Býk):** Hráč uhodl správné číslo na správné pozici.
* **Cow (Kráva):** Hráč uhodl správné číslo, ale nachází se na jiné pozici.

Hra končí ve chvíli, kdy hráč získá 4 bulls.

## Funkce a vlastnosti kódu
* **Validace vstupu:** Program neustále kontroluje vstupy uživatele (zda jde o číslo, zda má správnou délku, neobsahuje duplicity a nezačíná nulou) a vrací srozumitelné chybové hlášky.
* **Počítání času a pokusů (Bonus):** Po úspěšném uhodnutí hra vypíše, kolik pokusů to hráči trvalo a jaký byl celkový čas hry.
* **Opakování hry (Bonus):** Po skončení má hráč možnost hru okamžitě restartovat a hrát znovu.
* **Čistý kód:** Logika je rozdělena do samostatných funkcí s využitím type hints a docstrings. Kód neobsahuje tzv. "hardcoded" hodnoty, využívá konstanty.

## Jak program spustit
Ke spuštění hry nejsou vyžadovány žádné dodatečné externí knihovny, stačí mít nainstalovaný Python (verze 3.x).

Spuštění přes terminál:
```bash
python3 main.py
```