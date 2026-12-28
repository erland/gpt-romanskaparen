# Installation och användning

Se README.md för de sex distributionsmålen. Claude Plugin har den genererade ingången `/romanskaparen:start`. Den routar till romanplanering, kapitelproduktion, revisionssakerhet eller publicering.

För textbaserade värdar finns de fem kunskapsmanualerna och den fullständiga textprojektionen av projektmallen i knowledge-upload. Skill-paketen för planering och revisionssäkerhet innehåller `assets/romanprojekt-template.json`, med alla kanoniska mallfiler i klartext och SHA-256. Kör `python scripts/materialize_roman_template.py assets/romanprojekt-template.json <tom-arbetskatalog>` relativt Skill-katalogen för att återställa alla sökvägar inklusive dolda GitHub Actions. Kör sedan integritetsverktyget före leverans. Inga nästlade ZIP-filer används.

Vid befintligt romanprojekt: använd endast den valda projekt-ZIP-filen, inte en mall eller en gammal version. Om Python och säker arkivhantering inte är tillgänglig: erbjud enbart textbaserad bearbetning. Vid Plugin-fallback bifoga versionens separata Engine ZIP och kör deklarerat självtest efter manifest- och hashkontroll.

Custom GPT är inte längre ett aktivt distributionsmål. Den gamla sammanslagna instruktionen finns kvar som kompatibilitetsprojektion.
