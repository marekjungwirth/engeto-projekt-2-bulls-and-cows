# Projekt 2: Bulls & Cows / Project 2: Bulls & Cows

**[Česky](#česky) | [English](#english)**

---

# Česky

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

---

# English

This project is an implementation of the classic logic game Bulls and Cows in Python, played directly in the terminal.

## Rules
At the start, the computer generates a random 4-digit secret number. The number:
* contains only unique digits (no digit repeats),
* does not start with zero.

The player's goal is to guess the number in as few attempts as possible. After each guess, the program answers with "bulls" and "cows":
* **Bull:** the player guessed a correct digit in the correct position.
* **Cow:** the player guessed a correct digit, but in a different position.

The game ends when the player gets 4 bulls.

## Code features
* **Input validation:** the program keeps checking the player's input (that it is a number, has the right length, has no duplicates and does not start with zero) and returns clear error messages.
* **Time and attempt tracking (bonus):** after a successful guess, the game prints how many attempts it took and the total game time.
* **Play again (bonus):** after the game ends, the player can restart it right away.
* **Clean code:** the logic is split into separate functions with type hints and docstrings. There are no hardcoded values; the code uses constants.

## How to run
No external libraries are needed, only Python 3.x.

From the terminal:
```bash
python3 main.py
```
