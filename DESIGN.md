# Profil-README: Recherche und Designentscheidungen

## Leitidee: „Live-Testlauf“
Das Profil zeigt einen Testlauf: Der Header führt ihn beim Laden einmal vor, und die Live-Panels zeigen echte Prüfergebnisse von heute. Das passt zum Schwerpunkt „testing first“ und ist belegbar statt behauptet.

## Was die Recherche ergab
- Personaler überspringen Badge-Wände, Statistik-Widgets und Deko-Animationen. Was zählt, sind wenige, schnell verständliche Projekte mit Belegen.
- GitHub entfernt JavaScript und CSS aus dem README. CSS **innerhalb** einer SVG-Datei aus dem eigenen Repo funktioniert aber, also sind Animationen nur in SVGs möglich.
- Hover gibt es in Bildern nicht. Die einzige echte Interaktion ist `<details>`/`<summary>`.
- Dynamische Inhalte entstehen stabil über eine geplante GitHub Action, die Dateien erzeugt und committet (Muster von Simon Willison). Fremde Statistik-Dienste fallen oft aus.
- Hell und dunkel nur über `<picture>`. Die GitHub-Apps zeigen angeblich immer hell, darum muss die helle Variante für sich gut aussehen.

## Entscheidungen
| Element | Entscheidung | Warum |
|---|---|---|
| Header | Name blendet ein, die Haken zeichnen sich nacheinander, der Akzentbalken füllt sich. Läuft einmal (ca. 2,5 s) und steht dann. | Bewegung mit Bedeutung (Testlauf), danach Ruhe |
| Live checks | Ruft täglich Portfolio, GitV und Hobbook auf: Statuscode, Antwortzeit, Balken, PASS/SLOW/FAIL. Grüner Punkt pulsiert dezent. | Echter, ehrlicher Beleg; ein Cold Start bei Render heißt SLOW |
| Recent commits | Die letzten 5 eigenen Commits aus öffentlichen Repos | Zeigt, dass gearbeitet wird, ohne Contribution-Graph |
| Projekte | `<details>` je Projekt, Belege aufklappbar | Einzige echte Micro-Interaction auf GitHub; kurze Übersicht, Tiefe auf Wunsch |
| Barrierefreiheit | `prefers-reduced-motion` schaltet alle Animationen ab. Jede Grafik hat einen Alternativtext mit den Daten. Der Status steht zusätzlich als Text im README. | Lesbar ohne Bilder und ohne Bewegung |
| Weggelassen | Badges, Skill-Icons, Statistik-Dienste, Snake, Emojis, Tipp-Animation | Kein generisches Muster, keine fremden Ausfälle |

## Technik
- `scripts/build.py` erzeugt alle SVGs (hell und dunkel) und schreibt die Statuszeile zwischen `<!-- status:start -->` und `<!-- status:end -->`.
- `.github/workflows/update.yml` läuft täglich um 05:17 UTC und auf Knopfdruck. Es committet nur, wenn sich etwas geändert hat.
- Nur Python-Standardbibliothek, keine Abhängigkeiten. Commits kommen über die Repos-API, weil die Events-API keine Commit-Listen mehr liefert.

## Pflege
- Kennzahlen gemeinsam mit `portfolio/src/data/projects.ts` aktualisieren.
- Weitere Live-Demo hinzufügen: in `TARGETS` in `scripts/build.py` eintragen.
