# System Builder – Status

## Aktuellt steg

**SB-77 – GPT Byggaren 1.7.1 och Claude Plugin-startskill.**

System Builders föreslagna version är 1.6.1 (tidigare 1.6.0). Byggmotorn är 1.7.1. Canonical beteende, åtta domänskills och domänkontrakt är bevarade. Claude Plugin får ett nionde, genererat skill: `/system-builder:start`.

Sex aktiva runtime-distributioner: Chat ZIP, Claude Projects, Claude Skills, Claude Plugin, OpenCode och OpenAI Plugin. Custom GPT är historiskt.

Lokala kontroller: originalmotorns självtest, full migrerad CI, kanonisk lint, sex runtimepaket och projekt-ZIP, Skill-resursparitet, start-routingstruktur, kontrakt, E2E-scenarier och enhetstester. Ingen funktionell hostparitet eller installation i Claude har verifierats.

## Nästa åtgärd

Granska migrations-PR och GitHub CI; installera Claude Plugin och provkör start-routing med ett representativt CREATE-/CHANGE-flöde innan release. Se `MIGRATION.md`.
