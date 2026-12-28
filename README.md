# Romanskaparen 1.4.1

Romanskaparen hjälper till att planera, skriva, revidera, versionshantera och publicera romaner med en revisionslåst projektmodell. Samma fyra kanoniska Skills används i sex distributioner.

## Användning

- **ChatGPT Chat:** bifoga `romanskaparen-chat-1.4.1.zip` och be modellen läsa START-HERE.md.
- **ChatGPT Plugin:** installera Plugin-paketet. Använd Engine ZIP för filarbete om direkt körning av Skill-resurser inte är möjlig.
- **Claude Projects:** använd projektinstruktionen och Knowledge i Claude Project-paketet; faktisk filkörning krävs för revisionsarbete.
- **Claude Skills:** installera relevanta Skills från paketet.
- **Claude Plugin:** installera paketet och starta via `/romanskaparen:start`, alternativt anropa en specifik Skill.
- **OpenCode:** packa upp OpenCode-paketet i arbetsytan och följ AGENTS.md.

Om värden saknar Python, arkiv- eller filhantering får den endast erbjuda textbaserad hjälp och aldrig påstå att en ändring är sparad.

## Kanoniska källor

- `src/instructions/core.md` och `src/instructions/skills/*/behavior.md`: gemensam kärna och fyra ansvar.
- `gpt-instructions.md`: verifierad sammanslagen kompatibilitetsprojektion.
- `knowledge-upload/05-projektstruktur-och-synk.md`: obligatorisk transaktionsmanual.
- `templates/romanprojekt/`: enda kanoniska romanprojektmall, inklusive oförändrade valfria GitHub Actions och publiceringsskript.
- `portable/romanprojekt-template.json` och `knowledge-upload/project-template-bundle.md`: genererade, fullständiga mallprojektioner. JSON-filen innehåller sökvägar, klartext och SHA-256 per fil, inte ett inbäddat arkiv. Materialisera den med `scripts/materialize_roman_template.py` i en tom katalog. Uppdatera båda med `python scripts/sync_portable_template.py` efter malländring.

Vid nytt eller migrerat projekt måste integritetsverktyget initiera manifestet innan första verifierade leverans. Vid varje sparad transaktion väljs exakt en uttrycklig käll-ZIP, revision och hash låses, endast explicit tillåtna filer ändras, revisionen ökas exakt en gång och den färdiga ZIP-filen öppnas och verifieras igen. Befintliga kapitel får inte oavsiktligt ändras.

## Lokal byggning

Projektet använder oförändrade bygg-/distributionsvalidatorer från GPT Byggaren 1.7.1, versionslåsta i källan. Python 3.12 och `pyyaml jsonschema` rekommenderas.

```bash
export PYTHONDONTWRITEBYTECODE=1
python scripts/sync_portable_template.py --check
python scripts/lint_gpt_project.py --project-root .
python scripts/build_distributions.py --project-root . --version 1.4.1
python scripts/validate_distributions.py --project-root .
python scripts/validate_generated_delivery.py --project-root . --dist-dir dist --require-current-targets
python scripts/test_portable_template_assets.py
python scripts/test_engine_package.py
```

Bygger Project ZIP, sex runtime-ZIP, separat Engine ZIP, SHA256SUMS.txt och DELIVERY-MANIFEST.json. Inget distributionsnamn har gpt-prefix. Custom GPT är historiskt och byggs inte. CI och release använder samma motor; publicerad GitHub release-tag är versionskälla.

Bokexport kräver Pandoc, och PDF kräver XeLaTeX. Befintliga romanprojekt kan frivilligt använda de två GitHub Actions-arbetsflödena i själva romanmallen; de ändrar aldrig manusets revision.

## Status

Se STATUS.md och docs/development-plan.md. Lokal deterministisk verifiering är inte liktydig med fungerande värdmiljöparitet. GitHub CI och levande värdmiljötester återstår före release.
