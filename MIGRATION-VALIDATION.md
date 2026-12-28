# Migreringsverifiering

Källans 30 mallfiler bevarade, inklusive revisioner, Pythonverktyg och valfria GitHub Actions. Canonical fyra skills behållna. Den första automatiska kopieringsmigreringen blockerades av Claude Plugins förbud mot direkta .github-sökvägar. Det löstes med en deterministisk, verifierad mall-ZIP som Skill-asset; ingen validator ändrades eller försvagades. Den genererade startskillen routar till samma fyra skills.

Byggmotorns test, kanonisk lint, distributionsvalidering för sex mål, projektspecifika stateful regressioner, mallens innehåll, ZIP-roundtrip, workflow-paritet, kontrollsummor och separat Engine-test körs lokalt. Live-värdparitet, Github Actions och faktisk bokgenerering är inte verifierade.

OpenCode: originalmotorns generiska bokwrappers är inte kompatibla med projektets CLI. De exponeras därför inte. Publiceringsskillen behåller skriptresurserna och använder dem direkt med korrekta flaggor. Integritetswrappern erbjuder verify/status; init, audit-legacy och commit körs via deklarerat Pythonverktyg i godkänd shell. Live-körning i OpenCode återstår.

Patch 1.4.1: Claude avvisade den nästlade mall-ZIP:en vid import. Den tidigare lösningen ersätts därför med en klartext-JSON och en materialiserare som kontrollerar hash/säkra relativa sökvägar innan den skapar mallen i en tom katalog. Den ursprungliga mallen och dess valfria workflow-filer förblir byte-identiska. Samtliga arkiv testas nu för nästlade ZIP-filer.
