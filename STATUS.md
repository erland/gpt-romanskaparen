# Status – Romanskaparen 1.4.1

Version 1.4.0 är mergad och taggad. Vid verklig Claude-import rapporterade användaren att den nästlade romanmall-ZIP:en blockerades. Patch 1.4.1 ersätter den med klartext-JSON och en deterministisk materialiserare utan att ändra någon av de 30 kanoniska mallfilerna.

Lokalt verifierat: byte-identisk materialisering, init/verify, avvisning av felaktiga hashvärden eller osäkra sökvägar samt frånvaro av nästlade ZIP-filer i samtliga åtta arkiv. Claude-import av den nya versionen är ännu inte verifierad i värdmiljön.

Nästa: granska patch-PR, kör GitHub CI, publicera v1.4.1 och testa faktisk Claude-import.
