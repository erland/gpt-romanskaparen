# Utvecklingsplan – 1.4.0

Migrering från källcommit 3db8785fd2c09036dc62fd8a6bf0f0d159a5095d och senaste projekttagg v1.3.3 till GPT Byggaren 1.7.1.

- [x] Inventering: domänbeteende, projektmall och källkontrakt.
- [x] Projektmodell: bevara fyra skills, stateful kontrakt och sex mål.
- [x] Motor: originalmotor installerad och självtestad; separat projekt-Engine med exekverbart integritetstest.
- [x] Sex distributioner: kanoniska paket och strukturella validatorer.
- [x] Dokumentation och filhygien: uppdaterade dokument, workflows, resursägarskap och ersatta legacy-byggare.
- [x] Lokal slutverifiering: kanonisk lint, regressionsgrindar, arkiv och kontrollsummor.

Nästa: överför till GitHub och granska diff samt kör CI. Därefter verifiera faktisk ZIP- och Pythonhantering i varje värd, och testa publiceringsflöde med Pandoc/XeLaTeX inför release.

## Patch 1.4.1 – Claude-import

- [x] Ersätt nästlad ZIP med klartext-JSON och deterministisk materialiserare.
- [x] Testa alla arkiv, byte-identisk mall, init/verify och felhantering.
- [ ] Granska CI, publicera patch och verifiera faktisk Claude-import.
