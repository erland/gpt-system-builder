# System Builder – Status

## Aktuellt steg

**SB-76 – GPT Byggaren 1.7.0 och Claude Plugin.**

System Builder har versionsförslag 1.6.0 (tidigare 1.5.0). Motorns version är separat: 1.7.0. Canonical beteende, åtta skills och domänkontrakt är bevarade.

Sex aktiva runtime-distributioner: Chat ZIP, Claude Projects, Claude Skills, Claude Plugin, OpenCode och OpenAI Plugin. Custom GPT är historiskt.

Lokalt bygg och validering för samtliga sex runtime-paket och projekt-ZIP, kanonisk lint, Skill-resursparitet, kontrakt och två E2E-scenarier samt 18 enhetstester har passerat. Ingen funktionell hostparitet eller installation i Claude har verifierats.

## Nästa åtgärd

Granska migrations-PR och GitHub CI, installera Claude Plugin och provkör ett representativt CREATE-/CHANGE-flöde innan release. Se `MIGRATION.md`.
