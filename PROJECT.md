# PROJECT – Romanskaparen

Produktversion 1.4.1; GPT Byggaren-motor 1.7.1. Källbas: GitHub main 3db8785fd2c09036dc62fd8a6bf0f0d159a5095d (senaste tagg v1.3.3).

Stateful projektmodell: exakt en explicit käll-ZIP, manifest som auktoritet, monoton revision, parent_revision, fil- och kapitelhashar, allow-list och slutverifiering av återöppnad leverans.

Fyra oförändrade ansvar: romanplanering, kapitelproduktion, revisionssakerhet, publicering. Claude Plugin får dessutom genererad startskill. Kanonisk källa är src/instructions/core.md och modulariserat beteende, inte genererade runtimepaket.

De sex distributionsmålen är byggaktiverade. Värdberoende filtransaktioner är inte verifierade i faktiska värdar. Separat Romanskaparen Engine innehåller den oförändrade mallen, dess Pythonverktyg och ett verkligt integritetssjälvtest. Se runtime-parity.yaml.

Arbetsflöde: GitHub; leverans som verifierad projekt-ZIP inför granskning/överföring. Se docs/development-plan.md.

Patch 1.4.1: Den portabla mallen är nu klartext-JSON med SHA-256 och en deterministisk materialiserare; inga nästlade ZIP-filer i distributionspaketen.
