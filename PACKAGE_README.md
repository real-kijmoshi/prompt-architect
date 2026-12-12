# Ultimate Prompt Architect v4.0

**Adaptive prompt design + failure-driven optimization.**

Wersja oparta na załączonym v3. Zamiast dokładać kolejne instrukcje do system promptu, v4 skraca rdzeń, rozdziela routing, wskazówki zależne od modelu i metodologię, a do pakietu dodaje wykonywalny, lokalny framework ewaluacji. Rdzeń ma 722 słowa według prostego liczenia whitespace (v3: 1327, ok. 46% mniej). To nie jest pomiar tokenów ani skuteczności.

## 1. Użyj w ChatGPT, Claude lub osobnym agencie

1. Wklej `SYSTEM_PROMPT.md` do instrukcji projektu / system promptu generatora.
2. Dołącz pliki z `reference/` jako bazę wiedzy, jeżeli środowisko potrafi je odczytać. Nie wklejaj ich wszystkich do zawsze ładowanego promptu. W interfejsie bez dostępu do plików sam rdzeń wystarcza do podstawowego działania.
3. Podaj intencję zwykłym językiem, np. `Napisz krótki prompt do Codex: dodaj passkeys bez przebudowy istniejącego auth. Agent ma repo i testy.`

Możesz też użyć `skills/prompt-architect/SKILL.md` jako samodzielnego skilla w środowisku obsługującym format Agent Skills. Skopiuj folder skilla zgodnie z dokumentacją własnego harnessu. Zawiera cały rdzeń; materiały referencyjne są opcjonalne i poza tym folderem. Nie instaluj skilla i rdzenia jednocześnie jako dwóch zawsze aktywnych zestawów reguł. Ten pakiet projektuje prompty, nie zastępuje instrukcji AGENTS.md w repo wykonawczym.

## 2. Zawartość

| Plik | Rola |
|---|---|
| `SYSTEM_PROMPT.md` | Krótki, samowystarczalny rdzeń; hierarchia, routing, skalowanie, autonomia, gate. |
| `reference/ROUTER.md` | Wybór artefaktu, intencji i sekcji referencyjnych. |
| `reference/MODEL_PROFILES.md` | Warunkowe wskazówki dla rodzin modeli i harnessów. |
| `reference/HANDBOOK.md` | Zachowana i opatrzona korektami baza wiedzy v3. |
| `reference/TEMPLATES_AND_EVALS.md` | Zachowane szablony i przykłady v3; historyczne przypadki testowe. |
| `reference/OPTIMIZATION.md` | Diagnoza błędów, iteracja i rejestr hipotez. |
| `reference/EVAL_PROTOCOL.md` | Definicje pomiarów, ograniczenia i procedura promocji. |
| `reference/SOURCE_AUDIT.md` | Powiązanie 20 oryginalnych i 4 dodatkowych źródeł z decyzjami v4. |
| `baselines/v3.md` | Oryginalny system prompt v3, niezmieniony. |
| `evals/cases.jsonl` | 44 przypadki: 35 prompt-level, 9 downstream text-only; trzy splity. |
| `bench.py` | Porównanie wersji i ograniczona pętla proponowania zmian. |
| `tests/test_bench.py` | Testy mechaniki, w tym integracja z lokalnym adapterem-fixture. |

## 3. Uruchom benchmark

Wymagany Python 3.10+; brak zewnętrznych bibliotek. Najpierw uruchom bezpłatne testy lokalne i dry-run:

```bash
python3 -m unittest discover -s tests -v
python3 bench.py compare --split validation
python3 bench.py optimize --rounds 1
```

Bez `--live` runner wypisuje plan oraz maksymalną liczbę wywołań i niczego nie wysyła. Domyślne `compare` porównuje rdzenie v3/v4. Referencje nie są automatycznie ładowane; ten tryb izoluje wpływ system promptu. Wyniki porównania pełnych harnessów wymagają dodatkowej integracji.

### Live: OpenAI Responses API (opcjonalne)

Ustaw `UPA_API_KEY` w środowisku w bezpieczny sposób, np. przez menedżer sekretów. Nie wpisuj klucza do plików. Ustaw `GEN_MODEL`, `JUDGE_MODEL`, `EXEC_MODEL` na rzeczywiście dostępne identyfikatory (najlepiej konkretne snapshoty). Wybierz mocnego, skalibrowanego sędziego. Każde polecenie poniżej może generować koszty; subskrypcja aplikacji nie oznacza bezpłatnego API.

```bash
python3 bench.py compare --split validation --trials 2 \
  --generator "$GEN_MODEL" --judge "$JUDGE_MODEL" \
  --executor "$EXEC_MODEL" --max-calls 150 --out runs/validation-v3-v4 --live
```

`--out` musi wskazywać nieistniejący katalog. Limity to maksymalna liczba zapytań, timeout i limit tokenów wyjściowych na zapytanie. Nie jest to limit kosztu w walucie. Prawdziwy model i użycie tokenów są zapisywane, jeżeli provider je zwraca. Żądania są samodzielne, bez narzędzi wykonawczych; API wysyła tekst na oficjalny endpoint OpenAI.

### Live: inny provider / własna infrastruktura

`--backend command --command 'python3 my_adapter.py'` używa wskazanego przez Ciebie zaufanego programu, bez shella. Adapter otrzymuje przez stdin JSON z polami `model`, `instructions`, `input`, `max_output_tokens`. Zwraca przez stdout JSON w postaci `{"text":"...","model":"actual-id","usage":{"input_tokens":123,"output_tokens":45,"total_tokens":168},"status":"completed"}`. `usage` i `model` są opcjonalne; brak danych nie jest zerem. Adapter sam obsługuje auth, endpoint i ustawienia providera. Nie dołączono gotowych adapterów Claude/Cursor/Codex CLI; ich implementacja jest rozszerzeniem. Testowy adapter używany w unit testach nie jest modelem.

## 4. Optymalizacja oparta na błędach

```bash
python3 bench.py optimize --rounds 2 --trials 1 \
  --generator "$GEN_MODEL" --judge "$JUDGE_MODEL" --executor "$EXEC_MODEL" \
  --max-calls 200 --out runs/optimization-1 --live
```

Runner: (1) ocenia baseline na walidacji, (2) uruchamia development, (3) wysyła do modelu tylko przypadki niepowodzeń z development i aktualny prompt, (4) zapisuje propozycję, (5) sprawdza bramkę na validation. Nie nadpisuje `SYSTEM_PROMPT.md`. Wynik `selected.md` to kandydat, nie automatycznie wdrożony prompt.

Następnie porównaj go z bazą na nowych przypadkach testowych, których autor i optymalizator nie użyli do strojenia. Bundled split test służy wyłącznie do pilotażu i testu izolacji procedury:

```bash
python3 bench.py compare --split test \
  --candidate base=SYSTEM_PROMPT.md --candidate proposed=runs/optimization-1/selected.md \
  --generator "$GEN_MODEL" --judge "$JUDGE_MODEL" --executor "$EXEC_MODEL" \
  --out runs/holdout-1 --live
```

Przy własnym zbiorze użyj `--cases /path/to/cases.jsonl`, nadając unikalne ID, split oraz kontrakt przypadku wg przykładów. `--trials` kontroluje liczbę powtórzeń, `--seed` kolejność, nie losowość modelu. Pliki `manifest.json`, `records.jsonl` (lub osobne logi rund), `summary.json` i migawki promptów umożliwiają audyt. Wyniki są zapisywane lokalnie i zawierają pełny tekst modelu; stosuj redakcję i nie commituj prywatnych danych. Do modelu mogą trafić pełne logi błędów: nie testuj na sekretach.

## 5. Status wydania

- Oryginalny v3 zachowany jako baseline; 20 źródeł z pierwotnego zestawu ponownie otwartych, 4 dodatkowe uwzględnione w audycie. Nie przeprowadzono pięciu pełnych odczytów każdej strony.
- 13 lokalnych testów mechaniki: PASS (deterministyczne fixture, nie prawdziwy model). Dry-run porównania i optymalizacji: PASS.
- Benchmark live v3/v4: NOT_RUN. Optymalizacja na prawdziwym modelu: NOT_RUN. Skuteczność agentów w repo, koszt i latencja live: NOT_VERIFIED.
- Metoda inspirowana reflective optimization (GEPA), ale prostsza: pojedynczy kandydat na rundę, nie pełna implementacja GEPA.

Dodatkowe instrukcje, progi, podział zbioru i architektura runnera są decyzjami projektowymi autora v4, a nie zaleceniami liczbowymi wprost ze źródeł. Szczegóły w `reference/EVAL_PROTOCOL.md`.
