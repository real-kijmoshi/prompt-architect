# prompt-architect

Generator promptów dla agentów AI (Codex, Claude Code, Cursor, ChatGPT, API). Wklejasz jeden krótki prompt z linkiem, czat pobiera instrukcje z tego repo i oddaje gotowy prompt do skopiowania.

## Jak używać w czacie

**1. Starter: raz na początku czatu.** Opisz projekt w skrócie. Czat pamięta to przy każdym kolejnym prompcie.

```text
Przeczytaj https://raw.githubusercontent.com/real-kijmoshi/prompt-architect/main/BOOTSTRAP.md i działaj według niego w tej rozmowie.

Projekt (big picture):
- Co to jest: [np. przeglądarkowa gra ski-resort builder]
- Stack: [np. TypeScript, Vite, Three.js]
- Gdzie jest kod / repo: [link albo "agent ma dostęp do repo"]
- Cel na teraz: [np. dopracować system wyciągów]
- Ograniczenia i zasady: [np. bez nowych bibliotek, mobile musi działać]
- Narzędzie, do którego będą prompty: [np. Codex / Claude Code]

Potwierdź jednym zdaniem, że wczytałeś instrukcje, i czekaj na zadania.
```

**2. Mini prompt: każde kolejne zadanie.**

```text
zrób prompt: [co agent ma zrobić]
```

W nowym czacie bez startera wystarczy jedna linijka:

```text
Przeczytaj https://raw.githubusercontent.com/real-kijmoshi/prompt-architect/main/BOOTSTRAP.md i zrób prompt do [narzędzie]: [zadanie]
```

Jeśli wygenerowany prompt nie zadziała, wklej, co się stało: `nie zadziałało: [co agent zrobił / błąd]. Popraw prompt.`

Czat musi umieć otwierać linki (przeglądanie sieci włączone). Jeśli nie umie, wklej mu treść `SYSTEM_PROMPT.md` ręcznie.

## Co jest w repo

| Plik | Do czego |
| --- | --- |
| `BOOTSTRAP.md` | Punkt wejścia dla czatu: ładuje rdzeń i mówi, kiedy sięgać po resztę |
| `SYSTEM_PROMPT.md` | Rdzeń Prompt Architect v4 (możesz go też wkleić jako instrukcje projektu) |
| `reference/` | Router, profile modeli, handbook, szablony, optymalizacja, źródła |
| `skills/prompt-architect/` | Ta sama logika jako Agent Skill |
| `bench.py`, `evals/`, `tests/` | Benchmark porównujący wersje promptu (v3 vs v4), opis w `PACKAGE_README.md` |
| `baselines/v3.md` | Poprzednia wersja rdzenia do porównań |

Pełny opis pakietu, benchmarku i statusu walidacji: `PACKAGE_README.md`.
