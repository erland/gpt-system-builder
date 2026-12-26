# Migrering till GPT Byggaren v1.6.21

Källa: System Builder 1.3.2.

- Canonical System Builder-instruktion bevaras oförändrad i `runtime/canonical-instructions.md` och speglas i `src/instructions/system.md`.
- Ursprunglig projektprofil sparas som `gpt-project.legacy.yaml`.
- Ny `gpt-project.yaml` använder GPT Byggarens build-schema.
- De fem nya distributionsmålen ersätter Custom GPT: Chat ZIP, Claude Project, Claude Skills, OpenCode och ChatGPT Plugin.
- Originalets egna filer, tester, schema och utvecklingsdokumentation bibehålls.
- Ny runtime kräver förmågekontroll: GitHub, körmiljö, beständig state och deployment är inte garanterade av enbart paketering.
- Ingen ändring har gjorts direkt i GitHub.

## CI reconciliation for v1.4.1

Distribution targets now come exclusively from `gpt-project.yaml#build_system.targets`: project, chat, claude_project, claude_skills, opencode, plugin. The version 2 registry is a checked mirror. `scripts/ci-migrated.sh` and GitHub Actions use the canonical `build_distributions.py` and `validate_distributions.py`; historical custom-GPT distribution code is retained only as migration evidence and is no longer invoked by CI/release. Local structural tests are not evidence of installed platform behavior.

## Migrering till GPT Byggaren 1.7.0 – System Builder 1.6.0

- [x] Inventering: källan motsvarar GitHub main 46c4791807a28477838b0a40209a296bc1c9a307 (System Builder 1.5.0).
- [x] Projektmodell: runtime target contract 2, sex runtime-mål. Custom GPT förblir inaktivt.
- [x] Motor: originalengine 1.7.0, SHA-256 och självtest (63 filer; sju ZIP inklusive projekt). Installerad i projektkopian utan ändring av domäninstruktion eller åtta skills.
- [x] Distributioner: kanoniskt bygg och validering, explicit resurspolicy, jämförelse av OpenAI/Claude Plugin-skilltexter och paket.
- [x] Dokumentation och filhygien: uppdaterade README, PROJECT, STATUS, plan, CI och registry. Historiska validators/builders bevaras då de innehåller tidigare projektspecifika tester; de är inte den aktiva releasepipelinen.
- [ ] Slutverifiering: GitHub CI, installation i Claude och verklig hostexekvering samt funktionell paritet återstår.

Motorns migrationsrapport klassade projektspecifik Engine som granskningskrävande: de sex deklarerade skripten är generisk GPT-projektverktygskod, med verkliga workspace- och Python-beroenden. De bevaras som deklarerade Skill-resurser; ingen ny separat System Builder Engine aktiveras utan verifierat självtest och hostbehov.

Lokal gate: kanonisk lint före bygge, befintliga kontrakt- och E2E-kontroller, leveransvalidering för alla sex runtimes och projekt-ZIP, 18 enhetstester. Ingen release har publicerats.

## Migrering till GPT Byggaren 1.7.1 – System Builder 1.6.1

- [x] Inventering: GitHub main `23cb209b8f348552f8648d59c1cb2f5c13209947`, 446 källfiler kontrollerade mot Git blob-SHA.
- [x] Projektmodell: sex befintliga aktiva runtime-mål och åtta canonical skills oförändrade.
- [x] Motor: bifogad originalengine 1.7.1, alla 135 manifesthashar och kanoniskt självtest godkända. Originalinstalleraren uppdaterad även i källprojektet; övriga projektspecifika och historiska kontroller bevarade.
- [x] Distributioner: sex runtime-ZIP och projekt-ZIP, kanonisk lint och validering. Claude Plugin har ett genererat nionde skill, `start`, och oförändrade åtta domänskills. Regression kontrollerar routing, manifest, scope och övriga pakets skilluppsättningar.
- [x] Dokumentation och filhygien: aktuell README, PROJECT, STATUS, plan och version; historiska bygg-/releasevalidators bevarade för spårbarhet, inte aktiva ersättningar för CI. Inga canonical källor ändrade eller filer raderade.
- [ ] Slutverifiering: GitHub CI och faktisk Claude-hostacceptans (installation, start-routing, exekvering och funktionell paritet). Ingen release publicerad.

Ingen separat System Builder Engine aktiveras: den säkra migrationen markerar de befintliga skripten som granskningskrävande (ingen separat verifierad Engine-selftest). Befintliga explicita Skill-resurser bevaras. Projektets releaseversion 1.6.1 skiljs från motorversion 1.7.1.
