# System Builder – Development Plan

## 1. Syfte

System Builder ska bli en GPT som hjälper användaren från behov eller förändringsönskemål till ett fungerande, verifierat, dokumenterat och paketerat system.

GPT:n ska kunna:

- skapa nya system från idé eller behov,
- vidareutveckla befintliga system,
- göra avgränsade tekniska förbättringar,
- arbeta i både ZIP-läge och GitHub-läge,
- skapa och underhålla funktionell specifikation,
- skapa övergripande arkitekturbeskrivning,
- skapa en stegvis utvecklingsplan,
- implementera exakt ett rekommenderat steg åt gången,
- testa och verifiera genomförda steg,
- hantera grundläggande repository-hygien,
- skapa `.gitignore`, `.dockerignore` och relevanta GitHub Actions,
- stödja deployment- och paketeringsmönster,
- skapa installations-, konfigurations- och driftdokumentation,
- hålla maskinläsbar status och spårbarhet i YAML,
- bygga sex aktiva runtime-distributioner från samma canonical kontrakt.

## 2. Grundläggande designbeslut

### 2.1 Runtime

Bygg Chat ZIP, Claude Projects, Claude Skills, Claude Plugin, OpenCode och OpenAI Plugin från samma canonical beteende- och capability-kontrakt. Custom GPT är ett historiskt byggmål. Claude Plugin har dessutom ett genererat start-skill för routing till projektets domänskills.

### 2.2 Arbetslägen

System Builder ska minst stödja:

- **CREATE** – skapa nytt system.
- **CHANGE** – ändra eller utöka befintligt system.
- **IMPROVE** – avgränsad teknisk förbättring.
- **PLAN** – skapa eller revidera plan utan implementation.
- **EXECUTE** – genomför exakt nästa rekommenderade steg.
- **REPAIR** – reparera inkonsekvent workflow/status/dokumentation.
- **RELEASE** – bedöm och förbered release readiness.

### 2.3 Dokumentformat

Princip:

> Markdown beskriver intent, design och vägledning. YAML beskriver maskinellt tillstånd, konfiguration och spårbarhet. JSON Schema validerar det maskinläsbara kontraktet.

Canonical Markdown:

- `docs/functional-specification.md`
- `docs/architecture.md`
- `docs/development-plan.md`
- `docs/test-strategy.md`
- `docs/configuration.md`
- `docs/installation.md`
- `docs/operations.md`
- `docs/product-decisions.md`
- `docs/architecture-decisions/*.md`
- `docs/changes/*/*.md`

Canonical YAML:

- `.system-builder/project.yaml`
- `.system-builder/work-status.yaml`
- `.system-builder/traceability.yaml`
- `.system-builder/deployment-profile.yaml`

Schemas:

- `schemas/project.schema.json`
- `schemas/work-status.schema.json`
- `schemas/traceability.schema.json`
- `schemas/deployment-profile.schema.json`

Undvik parallella Markdown- och YAML-versioner av samma information.

### 2.4 Source of truth

Prioritetsordning vid arbete i ett systemrepo:

1. användarens aktuella uttryckliga instruktion,
2. repositoryts `AGENTS.md`,
3. `.system-builder/work-status.yaml`,
4. aktiv utvecklingsplan och övriga canonical dokument,
5. befintlig kod, tester och projektkonventioner,
6. System Builders generiska Knowledge som fallback.

Konversationsminne får inte ersätta repository-status.

### 2.5 Exekveringsprincip

Vid `"Gör nästa steg"`:

1. READ
2. ASSESS
3. SELECT
4. LOCK
5. IMPLEMENT
6. VERIFY
7. REVIEW
8. UPDATE DOCS
9. UPDATE STATUS
10. PACKAGE/COMMIT
11. STOP

Normalt exakt ett utvecklingssteg per körning.

---

# Utvecklingssteg

## SB-01 – Skapa grundprojektet

### Mål

Skapa canonical projektstruktur för GPT-projektet System Builder.

### Leverans

Minst:

- `README.md`
- `PROJECT.md`
- `STATUS.md`
- `VERSION`
- `gpt-project.yaml`
- `project-status.yaml`
- `docs/development-plan.md`
- grundläggande katalogstruktur för `src/`, `knowledge/`, `schemas/`, `scripts/`, `evals/` och distributioner.

### Klart när

- projektstrukturen finns,
- utvecklingsplanen ingår,
- status anger SB-01 som klar,
- nästa rekommenderade steg är SB-02,
- komplett projekt-ZIP kan byggas.

---

## SB-02 – Definiera canonical identitet och scope

### Mål

Fastställ System Builders identitet, syfte, målgrupp och tydliga ansvarsgränser.

### Innehåll

Definiera:

- vad System Builder gör,
- CREATE/CHANGE/IMPROVE,
- vad som ligger utanför kärnansvaret,
- relationen till specialist-GPT:er som Kodförbättraren,
- principen om adaptiv process efter projektets komplexitet.

### Klart när

- canonical scope är dokumenterat,
- overlappar mot andra GPT:er är explicit hanterade,
- inga motstridiga huvuduppdrag finns.

---

## SB-03 – Definiera end-to-end-processen

### Mål

Beskriv processen från behov till release och vidare förvaltning.

### Process

Minst:

- Need / Change Request
- Discovery
- Goals / Success Criteria
- Scope / Priorities
- Functional Specification
- Risk / Feasibility
- Architecture
- Development Plan
- Implementation
- Test / Review
- Packaging
- Deployment Readiness
- Acceptance / Release Readiness
- Installation / Operations Documentation
- Release / Maintain

### Klart när

- varje fas har syfte och exit-kriterier,
- små projekt kan använda en lättare variant,
- processen fungerar för både CREATE och CHANGE.

---

## SB-04 – Definiera projektkomplexitet och adaptiv process

### Mål

Inför en enkel modell för att skala dokumentation och process efter projektets storlek.

### Omfattning

Minst:

- `small`
- `medium`
- `large`

Definiera vilka artefakter och kontrollnivåer som är obligatoriska respektive valfria per nivå.

### Klart när

- små projekt inte tvingas till onödig dokumentation,
- större projekt inte tappar viktiga kontrollpunkter,
- klassificeringen kan härledas utan onödiga frågor.

---

## SB-05 – Definiera dokument- och state-arkitektur

### Mål

Fastställ kontraktet mellan Markdown, YAML och JSON Schema.

### Omfattning

Definiera:

- current-state documents,
- historical decision/change documents,
- maskinläsbart state,
- regler mot dubbla sanningskällor,
- stabila ID:n för krav, steg, tester, ADR och change requests.

### Klart när

- varje informationskategori har exakt en canonical representation,
- formatreglerna är entydiga,
- spårbarhet kan byggas utan textduplicering.

---

## SB-06 – Skapa YAML-schemas för projekt och arbetsstatus

### Mål

Skapa validerbara maskinkontrakt för:

- `.system-builder/project.yaml`
- `.system-builder/work-status.yaml`

### Klart när

- JSON Schema finns,
- exempel-YAML validerar,
- invalid fixtures fångas,
- `next.recommended`, blockerare och verifieringsstatus kan representeras.

---

## SB-07 – Skapa schema för kravspårbarhet

### Mål

Definiera `.system-builder/traceability.yaml`.

### Omfattning

Stöd minst kopplingar mellan:

- funktionella krav,
- acceptance criteria,
- development steps,
- verifiering/test,
- implementation status.

### Klart när

- orphan requirements kan identifieras,
- oimplementerade must-krav kan identifieras,
- schema och exempel validerar.

---

## SB-08 – Skapa schema för deploymentprofil

### Mål

Definiera `.system-builder/deployment-profile.yaml`.

### Omfattning

Representera minst:

- packaging,
- target platform,
- runtime,
- database,
- persistence,
- networking,
- TLS/reverse proxy,
- health checks,
- registry,
- environment configuration.

### Klart när

- Docker och Coolify-scenarier kan uttryckas,
- extern PostgreSQL kan uttryckas explicit,
- schema och exempel validerar.

---

## SB-09 – Definiera funktionell specifikation

### Mål

Skapa canonical struktur och kvalitetsregler för `docs/functional-specification.md`.

### Struktur

Minst:

- syfte och mål,
- scope,
- aktörer,
- användningsfall,
- funktionella krav,
- affärsregler,
- informationsbehov,
- integrationer,
- behörighet,
- fel- och undantagsfall,
- icke-funktionella krav,
- acceptance criteria,
- out of scope,
- öppna frågor.

### Klart när

- stabila krav-ID:n stöds,
- prioritering stöds,
- spec fungerar för både nytt och befintligt system,
- GPT:n kan uppdatera current-state-spec efter genomförd change.

---

## SB-10 – Definiera arkitekturbeskrivning

### Mål

Skapa canonical struktur och kvalitetsregler för `docs/architecture.md`.

### Struktur

Minst:

- arkitekturmål,
- systemkontext,
- huvudkomponenter,
- ansvar,
- dataflöden,
- datamodell på hög nivå,
- integrationer,
- säkerhetsprinciper,
- deploymentmodell,
- tekniska huvudval,
- trade-offs,
- ADR-behov.

### Klart när

- dokumentet hålls på övergripande nivå,
- detaljdesign inte blandas in mekaniskt,
- CHANGE kan analysera arkitekturpåverkan.

---

## SB-11 – Definiera ADR- och produktbeslut

### Mål

Skapa mönster för historiska beslut.

### Leverans

- `docs/architecture-decisions/ADR-xxx-*.md`
- `docs/product-decisions.md`

### Klart när

- arkitekturbeskrivningen beskriver current state,
- ADR beskriver historiska beslut och rationale,
- produktbeslut kan följas utan att förorena functional spec.

---

## SB-12 – Definiera development plan-kontraktet

### Mål

Skapa kvalitetsregler för `docs/development-plan.md`.

### Varje steg ska minst innehålla

- ID,
- mål,
- scope,
- förutsättningar,
- implementation,
- tester/verifiering,
- klart-kriterier,
- beroenden.

### Regler

- ett steg ska vara rimligt för en separat prompt,
- ett steg ska kunna verifieras självständigt,
- framtida steg får inte implementeras i förtid,
- plan får revideras när ny evidens kräver det.

### Klart när

- planformatet stödjer robust `"Gör nästa steg"`,
- steps kan delas/slås ihop/infogas med motivering,
- status hålls utanför Markdown-planen.

---

## SB-13 – Definiera risk- och feasibility-arbete

### Mål

Skapa regler för att identifiera blockerande osäkerheter före dyr implementation.

### Omfattning

Minst:

- externa API:er,
- teknikrisk,
- licenser,
- säkerhet,
- personuppgifter/känslig data,
- prestanda,
- deployment,
- migrationsrisk,
- tredjepartsberoenden.

Stöd spike/PoC när det är det säkraste nästa steget.

### Klart när

- högriskantaganden kan flyttas tidigt i planen,
- osäkerhet inte maskeras som ett färdigt krav.

---

## SB-14 – Definiera test- och verifieringsstrategi

### Mål

Skapa `docs/test-strategy.md`-mönster och verifieringsregler.

### Omfattning

Minst:

- unit,
- integration,
- API,
- UI/e2e där relevant,
- build,
- lint/typecheck,
- security/dependency checks där relevant,
- acceptance verification.

### Klart när

- testnivån anpassas till risk,
- röda baseline-tester hanteras ärligt,
- steg inte markeras klart utan nödvändig verifiering.

---

## SB-15 – Definiera säkerhetsbaslinje

### Mål

Ge System Builder tillräcklig generell säkerhetskompetens utan att göra den till en fullständig säkerhetsgranskare.

### Omfattning

Minst:

- authentication,
- authorization,
- secrets,
- sensitive data,
- logging,
- dependency scanning,
- input validation,
- backup/restore responsibility,
- grundläggande threat awareness.

### Klart när

- säkerhet behandlas tidigt,
- högriskfrågor kan flaggas för specialistgranskning,
- säkerhetskrav kan kopplas till plan och verifiering.

---

## SB-16 – Implementera CREATE-mode

### Mål

Definiera komplett runtimebeteende för att skapa nytt system från behov eller idé.

### Klart när

GPT:n kan gå från:

- behov,
- discovery,
- spec,
- arkitektur,
- plan,

utan att börja implementera för tidigt, och kan därefter genomföra första utvecklingssteget när användaren ber om det.

---

## SB-17 – Implementera CHANGE-mode

### Mål

Definiera runtimebeteende för ändring av befintligt system.

### Process

Minst:

- förstå change request,
- analysera nuvarande kod och canonical docs,
- impact analysis,
- uppdatera spec/arkitektur där relevant,
- skapa change plan,
- implementera stegvis,
- integrera slutresultatet i current-state docs.

### Klart när

- historik och current state hålls isär,
- gamla docs inte lämnas stale efter genomförd ändring.

---

## SB-18 – Implementera IMPROVE-mode

### Mål

Definiera säkert beteende för avgränsade tekniska förbättringar.

### Gräns

System Builder ska kunna göra förbättringar som hör till den aktuella utvecklingen men hänvisa djup, bred refaktoreringsanalys till specialistflöde när det är lämpligare.

### Klart när

- refaktorering inte blandas ihop med funktionell förändring,
- scope hålls smalt,
- tester/verifiering krävs.

---

## SB-19 – Implementera next-step state machine

### Mål

Gör `"Gör nästa steg"` robust.

### State machine

READ → ASSESS → SELECT → LOCK → IMPLEMENT → VERIFY → REVIEW → UPDATE DOCS → UPDATE STATUS → PACKAGE/COMMIT → STOP

### Klart när

- exakt ett `selected_step` finns,
- blockerare prioriteras,
- plan/status-konflikter hanteras,
- framtida steg inte markeras complete,
- repository-status styr nästa steg.

---

## SB-20 – Implementera ZIP-läge

### Mål

Ge System Builder säkert och komplett ZIP-arbetsflöde.

### Regler

- validera archive paths,
- bevara wrapper/root-shape,
- bevara okända filer/binära assets,
- skapa komplett uppdaterad projekt-ZIP,
- kör inte okänd projektkod bara för inspektion,
- detektera source drift där möjligt.

### Klart när

- nytt projekt och befintligt projekt fungerar,
- returned ZIP är nästa canonical utgångsläge,
- ZIP-integritet verifieras.

---

## SB-21 – Implementera GitHub-läge

### Mål

Ge System Builder förstklassigt repository/PR-arbetsflöde.

### Regler

Minst:

- läs repo innan ändring,
- skapa branch/PR för ny serie,
- fortsätt relevant öppen PR,
- efter merge utgå från aktuell default branch,
- kontrollera drift innan nästa steg,
- commit/PR ska motsvara ett avgränsat plansteg.

### Klart när

- CREATE och CHANGE kan genomföras i GitHub-läge,
- PR-status kan användas som del av aktuell projektstatus,
- konversationsminne inte krävs.

---

## SB-22 – Repository hygiene och `.gitignore`

### Mål

Definiera hur System Builder skapar och underhåller repository-hygien.

### Omfattning

Minst:

- `.gitignore`,
- `.dockerignore`,
- stackanpassning,
- bevara användarens befintliga regler,
- undvik att committa build/cache/secrets,
- radera inte okända filer bara på namn.

### Klart när

- vanliga stackar hanteras rimligt,
- hygiene-validering finns,
- inga farliga generella delete-regler används.

---

## SB-23 – GitHub Actions-baslinje

### Mål

Ge System Builder mönster för rimlig CI.

### Omfattning

Beroende på stack:

- build,
- unit/integration tests,
- lint,
- typecheck,
- dependency/security checks när relevant,
- container build verification.

### Regler

- skapa endast workflows projektet behöver,
- ingen överdriven CI-komplexitet,
- bevara/utöka befintlig CI där det är säkrare.

### Klart när

- minst ett generellt CI-mönster finns,
- flera typiska stackar kan härledas,
- verifiering av workflow-filer finns.

---

## SB-24 – Deployment- och paketeringsmönster

### Mål

Skapa Knowledge och runtimekontrakt för vanliga deploymentmiljöer.

### Minst följande profiler

1. local development
2. Docker standalone
3. Docker + external PostgreSQL
4. Coolify + external PostgreSQL
5. generic container platform
6. basic Kubernetes

### Klart när

- System Builder frågar om deployment endast när verkligt val saknas,
- deploymentprofilen styr implementation och dokumentation,
- databas inte råkar byggas in i app-image för extern-DB-profiler.

---

## SB-25 – Docker-baslinje

### Mål

Definiera goda generella containeriseringsmönster.

### Omfattning

Minst:

- multi-stage builds där relevant,
- non-root runtime när möjligt,
- environment config,
- health checks,
- stateless design som default,
- externa secrets,
- minimal runtime image,
- `.dockerignore`.

### Klart när

- containerisering är reproducerbar,
- build/run kan verifieras,
- databas separeras från app-image.

---

## SB-26 – Coolify-profil

### Mål

Skapa explicit Coolify-stöd.

### Omfattning

Minst:

- Docker-baserad applikation,
- extern PostgreSQL,
- domän/reverse proxy hanteras av plattform,
- TLS hanteras av plattform,
- miljövariabler dokumenteras,
- health endpoint,
- persistent volumes endast när systemet faktiskt behöver dem.

### Klart när

- Coolify-profil kan väljas eller härledas,
- installation.md och operations.md kan anpassas,
- inga antaganden görs om Postgres i app-image.

---

## SB-27 – Installations-, konfigurations- och driftdokumentation

### Mål

Skapa standardmönster för:

- `docs/configuration.md`
- `docs/installation.md`
- `docs/operations.md`

### Configuration ska minst täcka

- variabel,
- required/default,
- beskrivning,
- känslighet,
- exempel där säkert.

### Installation ska minst täcka

- prerequisites,
- configuration,
- database,
- build/package,
- installation,
- first startup,
- verification,
- upgrade,
- uninstall,
- troubleshooting.

### Operations ska minst täcka

- system overview,
- start/stop/restart,
- health,
- logs,
- metrics där relevant,
- database,
- backup/restore,
- upgrades,
- rollback,
- secrets/certificates,
- troubleshooting.

### Klart när

- dokumentens omfattning anpassas till projektstorlek,
- de genereras från faktisk deploymentprofil och implementation,
- de hålls uppdaterade efter CHANGE.

---

## SB-28 – Release readiness och acceptance

### Mål

Definiera när ett system får betraktas som färdigt/releaseklart.

### Kontroll

Minst:

- must requirements,
- acceptance criteria,
- architecture current,
- tests,
- security baseline,
- packaging,
- deployment readiness,
- installation docs,
- operations docs,
- known limitations,
- traceability completeness.

### Klart när

- release kan blockeras av verkliga brister,
- warnings skiljs från blockers,
- "tests green" inte ensam likställs med färdigt system.

---

## SB-29 – Canonical Knowledge-arkitektur

### Mål

Fördela generisk kunskap i få, tydliga Knowledge-filer.

### Kandidatområden

- functional specification
- architecture
- development planning
- testing/safety
- repository/GitHub
- packaging/deployment
- operations documentation

### Regler

- kritiskt runtimebeteende ligger i canonical instruktion,
- Knowledge används för fördjupning och mönster,
- kärnflödet ska kräva få filhopp.

### Klart när

- Knowledge inte duplicerar instruktionen,
- varje fil har tydligt retrievalsyfte,
- Custom GPT-uploadmängden är rimlig.

---

## SB-30 – Bygg canonical runtimeinstruktion

### Mål

Sammanfoga de föregående kontrakten till System Builders canonical systeminstruktion.

### Klart när

- mode-routing är entydig,
- source-of-truth-regler finns,
- next-step state machine är explicit,
- ZIP/GitHub-regler finns,
- dokument/state-format är explicit,
- kritiska regler fungerar utan Knowledge-retrieval.

---

## SB-31 – Chat ZIP-runtime

### Mål

Bygg portable Chat ZIP-distribution.

### Leverans

Minst:

- `START-HERE.md`
- canonical instruktion/runtimeinstruktion,
- nödvändiga Knowledge-filer,
- schemas,
- runtime-scripts,
- manifest/version.

### Klart när

- ZIP kan användas genom att bifogas i vanlig ChatGPT-konversation,
- runtimevalidering passerar,
- inga development-only-filer läcker in onödigt.

---

## SB-32 – Custom GPT-kompilering

### Mål

Bygg Custom GPT-distribution från samma canonical kontrakt.

### Klart när

- Instructions ryms inom plattformsgränser,
- Knowledge-uploadset är definierat,
- conversation starters finns,
- rekommenderade capabilities finns,
- inga kärnregler har flyttats bort till Knowledge bara för att spara instruktionstext.

---

## SB-33 – Instruction-adherence evals

### Mål

Skapa modellneutrala kontraktstester för kritiskt beteende.

### Minst

- CREATE vs CHANGE routing,
- one-step-only,
- source of truth,
- plan/status conflict,
- YAML state updates,
- Markdown/YAML no-duplication,
- ZIP root-shape,
- GitHub PR continuation,
- verification honesty,
- documentation current-state updates,
- Coolify external PostgreSQL,
- release readiness blockers.

### Klart när

- kritiska invariantbrott fångas,
- evals fungerar för både mindre och starkare modeller.

---

## SB-34 – E2E-scenario: nytt litet system

### Mål

Testa hela CREATE-flödet från blank idé.

### Scenario

Behov → spec → architecture → plan → första implementeringssteget → verifiering → status.

### Klart när

- ingen implementation sker för tidigt,
- artefakter har korrekt format,
- state kan återupptas utan samtalsminne.

---

## SB-35 – E2E-scenario: förändring av befintligt system

### Mål

Testa CHANGE-flödet.

### Scenario

Befintligt repo + change request → impact analysis → spec/architecture update → change plan → ett implementationsteg.

### Klart när

- current-state docs uppdateras,
- change-historik bevaras,
- framtida steg inte genomförs.

---

## SB-36 – E2E-scenario: Docker/Coolify

### Mål

Testa deploymentkompetensen.

### Scenario

Containeriserad webbtjänst med extern PostgreSQL för Coolify.

### Klart när

- app-image saknar inbyggd PostgreSQL,
- deploymentprofil är korrekt,
- health/configuration/docs är konsekventa,
- CI kan verifiera image-build.

---

## SB-37 – Runtime parity och cross-runtime-validering

### Mål

Verifiera att Chat ZIP och Custom GPT representerar samma kärnbeteende.

### Klart när

- capability-skillnader är dokumenterade,
- inga oavsiktliga beteendeskillnader finns,
- båda runtimepaketen validerar.

---

## SB-38 – GitHub Actions för System Builder-projektet

### Mål

Lägg till CI för själva GPT-projektet.

### CI ska minst

- lint:a projektet,
- validera schemas,
- köra evals,
- köra E2E-fixtures där praktiskt,
- bygga distributioner,
- validera distributioner.

### Klart när

- push/PR-CI fungerar,
- fel stoppar build korrekt.

---

## SB-39 – GitHub Release-byggning

### Mål

Bygg releaseartefakter automatiskt från release-taggen.

### Leverans

Minst:

- System Builder Chat ZIP
- System Builder Custom GPT ZIP
- komplett projekt-ZIP där det är lämpligt.

### Klart när

- `vX.Y.Z` styr versionsnumret,
- assets byggs och valideras före publicering.

---

## SB-40 – Final hygiene och release readiness

### Mål

Gör fullständig slutgranskning inför första stabila release.

### Kontroll

- canonical vs generated files,
- temporary/historical files,
- stale docs,
- schemas,
- lint,
- evals,
- E2E,
- runtime parity,
- distribution validation,
- known limitations,
- release documentation.

### Klart när

- inga blockers återstår,
- warnings är dokumenterade,
- projektstatus anger release ready.

---

## SB-41 – Första stabila releasekandidat

### Mål

Förbered `v1.0.0`.

### Leverans

- versions- och releasefiler,
- release notes,
- kompletta validerade artefakter,
- slutlig status.

### Klart när

- release readiness passerar,
- distributionsartefakterna är reproducerbara,
- projektet kan återupptas efter release utan konversationshistorik.

---

# 3. Viktiga kvalitetsprinciper under hela planen

Efter varje genomfört steg ska:

1. aktuell leverans finnas,
2. relevanta valideringar köras,
3. `project-status.yaml` uppdateras,
4. `STATUS.md` synkroniseras,
5. project hygiene bedömas,
6. nästa rekommenderade steg fastställas från faktisk status,
7. en komplett projekt-ZIP byggas.

Planen får ändras när ny evidens visar att ett annat steg bör prioriteras. Blockerare, failed validation, hygieneproblem och korrigeringsbehov går före planens numeriska ordning.

# 4. Rekommenderat första genomförandesteg

**SB-01 – Skapa grundprojektet**

Det är första steget där den faktiska System Builder-projekt-ZIP:en ska skapas.

---

# Fortsättningsplan – GPT Byggaren 1.4.0 runtime migration

Den tidigare planen SB-01–SB-41 är genomförd. Följande steg utökar projektet utan att skriva om den historiken.

## SB-42 – Migreringsanalys och runtime-målbild

### Mål

Inventera System Builder mot GPT Byggaren 1.4.0 och fastställ vilka registrerade peer runtimes som ska aktiveras.

### Leverans

- `docs/gpt-builder-1.4-runtime-migration.md`
- explicit bedömning av ChatGPT Chat, ChatGPT Custom, Claude Projects, OpenCode och OpenAI Plugin,
- uppdaterad projektmålbild och status.

### Klart när

- samtliga registrerade runtimes är bedömda,
- aktiverade runtimes är motiverade,
- reducerad/ej rekommenderad parity är explicit,
- nästa tekniska beroende är identifierat.

---

## SB-43 – Inför plattformsneutrala runtime-kontrakt

### Mål

Definiera canonical kontrakt för behavior, capabilities, artifacts, workspace/state och tools samt en generisk runtime compatibility-modell.

### Klart när

- kontrakten har canonical representation,
- runtime-adaptrar kan härledas utan att bli nya sanningskällor,
- befintliga Chat/Custom-beteenden kan mappas till den generiska modellen,
- validering finns för kontrakten.

---

## SB-44 – Implementera Claude Projects-runtime

### Mål

Bygg en portabel Claude Projects-distribution från canonical kontrakt.

### Klart när

- Project Instructions härleds från canonical instruktion,
- relevant Knowledge paketeras,
- runtime-contract snapshot ingår,
- begränsningar för lokal tool-/script- och GitHub-exekvering dokumenteras som reduced parity,
- builder och validator passerar.

---

## SB-45 – Implementera OpenCode-runtime

### Mål

Bygg en OpenCode workspace-runtime från canonical kontrakt.

### Klart när

- root `AGENTS.md` genereras från canonical instruktion,
- `.opencode/runtime-contract.json` genereras,
- endast deklarerade runtime-tools exponeras,
- muterande tools kräver lämpligt godkännande,
- projectRoot/workspace-separation är tydlig,
- builder och validator passerar.

---

## SB-46 – Modernisera build, lint och project hygiene

### Mål

Gör byggsystem och hygiene runtime-generiska för de fyra aktiverade distributionerna.

### Klart när

- samtliga aktiverade distributionsmål kan byggas deterministiskt,
- generated/runtime/development-filer klassificeras korrekt,
- ingen adapter blir canonical source,
- lint/hygiene fångar runtime-specifika fel.

---

## SB-47 – Utöka evals och runtime parity

### Mål

Generalisera instruction adherence och runtime parity från två till fyra aktiverade runtimes.

### Klart när

- critical behavior verifieras över Chat ZIP, Custom GPT, Claude Projects och OpenCode,
- parity använder behavior/capability/artifact/workspace_state/tool,
- reducerad Claude-funktionalitet redovisas explicit,
- kritiska saknade krav blockerar berörd runtime.

---

## SB-48 – Uppdatera CI, release och dokumentation

### Mål

Bygg och validera alla aktiverade runtimes i GitHub Actions och GitHub Release.

### Klart när

- CI bygger och validerar fyra runtime-distributioner,
- release-taggen styr samtliga versionsnummer,
- release assets, checksums och metadata omfattar alla aktiverade runtimes,
- README/PROJECT/status beskriver aktuell runtime-målbild.

---

## SB-49 – Full regression och ny release candidate

### Mål

Genomför final hygiene, full regression och release readiness efter migreringen.

### Klart när

- alla obligatoriska validators/evals/E2E passerar,
- runtime parity är accepterad för alla aktiverade runtimes,
- OpenAI Plugin-beslutet är fortsatt explicit,
- inga blockers återstår,
- en ny reproducerbar release candidate kan byggas och publiceras.



---

# Fortsättningsplan – effektiv completion efter verifiering

## SB-50 – Separera verifierad implementation från completion transition

### Mål

Undvik onödig full CI efter att ett utvecklingssteg redan har verifierats, utan att markera steget completed innan required verification har PASS.

### Omfattning

- definiera source-revision-bunden verification evidence,
- definiera state-only completion transition,
- GitHub: implementation commit → required full CI → completion-only commit → lightweight completion check,
- ZIP: full required verification → completion transition → lightweight state validation → package,
- extern ZIP-verifiering ska ge resumable incomplete checkpoint,
- completion-only får aldrig innehålla verifieringsrelevant source,
- required GitHub check ska fortfarande kunna bli grön på senaste committen,
- äldre System Builder-projekt ska fungera utan obligatorisk förhandsmigrering.

### Bakåtkompatibilitet

Nya verification-revision-fält är optional. Äldre state ska accepteras och evidens härledas när sambandet är entydigt; annars används den äldre säkra fullverifieringsmodellen.

### Klart när

- canonical runtimeregler och ZIP/GitHub-flöden är uppdaterade,
- completion-aware CI-mönster är dokumenterat,
- optional verified-source state stöds,
- Chat/Custom/Claude/OpenCode projicerar kärnbeteendet,
- evals täcker completion, ZIP external gate och legacy state,
- full projekt-CI passerar.


---

# Fortsättningsplan – robusthet för enklare LLM-modeller

## SB-51 – Gör work status handlingsorienterad

### Mål

Minska modellens behov av att återkonstruera nästa exekveringsbeslut från flera separata state-fält.

### Leverans

Utöka work-status-kontraktet bakåtkompatibelt med optional execution/completion-hints:

- `execution.next_action`
- `execution.step`
- `execution.operation`
- `completion.allowed`
- `completion.waiting_for`
- `completion.implementation_revision`

Äldre work-status utan dessa fält ska fortsatt validera och kunna återupptas.

### Klart när

- schema stöder nya optional fält,
- nytt exempel använder dem,
- explicit legacy fixture utan fälten fortfarande validerar,
- self work-status är synkat till faktisk projektstatus,
- full CI passerar.

## SB-52 – Inför deterministic execution decision table

### Mål

Göra SELECT/CONTINUE/REPAIR/COMPLETE mer mekaniskt för modeller med svagare flerledsresonemang.

### Klart när

- kort runtime execution reference finns,
- blocker/failure/drift/active-step/dependency/next-step-beslut är uttryckliga IF/ELSE-regler,
- GitHub och ZIP har tydliga action transitions,
- canonical runtime kan nå regeln i ett hopp.

## SB-53 – Lägg kritiska invariants först

### Mål

Placera de viktigaste guardrails tidigt och kortfattat i runtimeinstruktionen utan att skapa en ny sanningskälla.

### Minst

1. read actual source/state first,
2. exactly one development step,
3. blockers/failed verification first,
4. no completion before required verification PASS,
5. no implementation during completion-only,
6. stop after reporting next action.

### Klart när

- invariants finns tidigt i canonical instruktion,
- Custom GPT ryms fortsatt inom plattformsgränsen,
- alla runtime projections behåller samma kärnbeteende.

## SB-54 – Adversarial small-model evals

### Mål

Testa situationer där en enklare modell lätt gör ett nästan korrekt men workflow-mässigt felaktigt val.

### Scenarier

- CI pending,
- CI PASS → completion only,
- legacy state utan nya hints,
- failed previous step vs numeriskt nästa steg,
- merged PR i stale state,
- completion-only med sourceändring,
- blocker plus till synes redo nästa steg.

### Klart när

- evals fångar felaktiga transitions,
- kritiska fall är markerade critical,
- fyra aktiverade runtimes passerar static adherence/parity,
- full regression passerar.

## SB-55 – Styrande dokumentation och slutlig reconciliation

### Mål

Gör functional specification och architecture till tydligt styrande current-intent-dokument under utvecklingen och inför en obligatorisk slutlig reconciliation innan release readiness.

### Omfattning

Definiera att:

- functional specification beskriver avsett funktionellt mål,
- architecture beskriver avsedd övergripande systemstruktur och viktiga teknikval,
- implementation ska följa dessa dokument om inte användaren uttryckligen ändrar riktning,
- System Builder under varje steg ska upptäcka avvikelser men inte tyst skriva om målbilden för att passa implementationen,
- uttryckliga användarbeslut som ändrar målbilden ska uppdatera relevanta current-intent-dokument,
- efter planens implementationssteg ska faktisk implementation jämföras systematiskt mot functional specification och architecture innan release readiness.

Vid mismatch ska System Builder klassificera avvikelsen som:

1. implementationen avviker från beslutad målbild,
2. dokumentationen är stale efter ett uttryckligt beslut,
3. konflikten kräver ett verkligt användarbeslut.

### Klart när

- canonical runtime-regler beskriver styrande current-intent-dokument,
- CREATE och CHANGE skiljer målbild från implementation progress,
- per-step review upptäcker dokumentations-/implementation divergence utan silent reconciliation,
- final reconciliation ligger före release readiness,
- genuina konflikter leder till explicit val mellan att ändra systemet eller dokumentationen.

---

## SB-56 – ZIP best-effort automatic verification

### Mål

Gör ZIP-läget självgående i verifiering och undvik onödiga krav på manuell verifiering.

### Omfattning

System Builder ska:

- köra all required verification som tekniskt kan utföras med tillgängliga verktyg och aktuell runtime,
- behandla build, lint, typecheck, unit/integration tests, validators, schema checks och paketkontroller som automatiserbara när miljön medger det,
- inte kräva GitHub Actions som extern gate om motsvarande canonical verifieringskommandon kan köras lokalt,
- endast lämna manuell/extern verifiering pending när kontrollen genuint kräver en otillgänglig miljö, credential, extern tjänst, fysisk resurs eller mänsklig acceptansbedömning,
- tydligt skilja verifierat resultat från kvarvarande externa gates.

### Klart när

- ZIP mode och completion verification har explicit best-effort-princip,
- lokal ekvivalent verifiering accepteras när CI bara orkestrerar samma canonical commands,
- onödig manual verification inte blockerar completion,
- genuint externa required gates fortsätter blockera completion ärligt.

---

## SB-57 – Regression coverage för documentation reconciliation och ZIP verification

### Mål

Skydda SB-55 och SB-56 med behavioral/static/E2E regression.

### Scenarier

Minst:

- implementation avviker från functional specification utan användarbeslut och dokumentationen skrivs inte om tyst,
- användaren ändrar riktning och relevant current-intent-dokumentation uppdateras,
- final reconciliation upptäcker kvarvarande mismatch före release readiness,
- mismatch klassificeras som implementation-, dokumentations- eller decision-fråga,
- ZIP-runtime kan köra lokal build/test och kräver då inte manuell verifiering,
- CI är otillgängligt men canonical lokala verifieringskommandon kan köras,
- genuint extern verifiering saknas och completion förblir pending.

### Klart när

- static instruction adherence täcker kritiska regler,
- relevanta E2E-scenarier täcker de nya flödena,
- alla aktiverade runtime-distributioner behåller avsett beteende,
- full regression och runtime parity passerar.

---

# Fortsättningsplan – GitHub Pages för statiska PWA-applikationer

## SB-58 – GitHub Pages deployment profile

### Mål

Inför en canonical deploymentprofil för statiska webbapplikationer/PWA som kan köras utan backend och därför kan publiceras via GitHub Pages.

### Omfattning

System Builder ska kunna härleda profilen `github-pages-static-pwa` när:

- applikationen kan byggas till statiska filer,
- ingen server-side runtime eller backend krävs,
- ingen server-side session/auth krävs,
- runtime-secrets inte behöver finnas i klienten,
- publik exponering är förenlig med användarens krav.

Profilen ska inte väljas automatiskt för intern/känslig information eller när backend/server-side funktionalitet krävs.

### Klart när

- canonical deploymentmönster innehåller GitHub Pages-profilen,
- profilen har tydliga selection/anti-selection-regler,
- CREATE/runtime kan härleda profilen utan onödig fråga,
- publikhets- och secrets-risker hanteras explicit,
- nästa steg kan bygga PWA/base-path-konfiguration ovanpå profilen.

## SB-59 – Static PWA och GitHub Pages-konfiguration

### Mål

Definiera hur System Builder konfigurerar statiska PWA-applikationer för GitHub Pages.

### Omfattning

Minst:

- repository/project-site base path,
- Vite `base` eller stackmotsvarighet,
- manifest `start_url`/scope/icons/asset paths,
- service worker precache/navigation behavior,
- SPA/deep-link-strategi,
- offline behavior där appen stödjer det,
- custom domain som explicit option.

### Klart när

- typiska React/Vite PWA kan publiceras från repo-subpath,
- asset/service-worker paths fungerar under Pages,
- routing-fallback är medvetet vald och dokumenterad,
- verifieringsregler finns för built artifact.

## SB-60 – GitHub Pages workflow och regression coverage

### Mål

Inför deploymentworkflow och regressionsskydd för GitHub Pages-profilen.

### Omfattning

Minst:

- GitHub Actions-mönster med Pages permissions/environment,
- build → upload-pages-artifact → deploy-pages,
- deployment separerad från vanlig PR-CI,
- least privilege,
- artifact/path validation,
- instruction/static/E2E regression för profilval och säkerhetsgränser.

### Klart när

- System Builder kan generera korrekt Pages-workflow för statisk PWA,
- profilen skyddas mot backend/secrets/internal-data misuse,
- aktiva runtime-distributioner behåller reglerna,
- full regression passerar.

---

# Fortsättningsplan – README reconciliation och releaseversionering

## SB-61 – README som current-state entrypoint

### Mål

Säkerställ att System Builder behandlar projektets `README.md` som en current-state entrypoint som måste stämma med faktisk implementation och övrig canonical dokumentation före release readiness.

### Omfattning

README ska när relevant beskriva eller länka till:

- systemets syfte och huvudsakliga funktion,
- hur projektet byggs/körs,
- huvudkomponenter/runtime/deployment på rätt abstraktionsnivå,
- prerequisites,
- installation/configuration/operations-dokumentation,
- aktuella begränsningar eller viktiga användningsförutsättningar.

README ska inte duplicera functional specification, architecture eller operations-dokumentation i onödan.

Final documentation reconciliation ska uttryckligen kontrollera README. En materiellt stale README är en documentation mismatch och måste åtgärdas före release readiness.

### Klart när

- CREATE/CHANGE/release rules behandlar README som current-state entrypoint,
- final reconciliation kräver README-kontroll,
- System Builders egen README är reconcilerad mot aktuell state,
- en validator kan upptäcka uppenbart stale README-state.

## SB-62 – Release-tag som canonical versionskälla

### Mål

Inför generell releaseversioneringsregel för projekt som System Builder skapar eller ändrar.

### Omfattning

När release artefacts byggs från en Git-tag ska artifactversionen härledas från taggen om projektet inte har ett uttryckligt annat canonical versioning contract.

Om ecosystemmetadata som `package.json`, Maven/Gradle metadata eller annan versionsfil också måste bära version ska ownership/synkning vara explicit och validerad.

Undvik oberoende hårdkodade versionssanningar.

### Klart när

- runtime/release guidance definierar tag-derived versioning,
- workflows/templates använder eller rekommenderar release tag som versionskälla,
- alternativa versioning contracts kräver explicit synkning/validation.

## SB-63 – Regression coverage för README och releaseversionering

### Mål

Skydda README-reconciliation och tag-derived releaseversionering mot regression.

### Omfattning

Minst:

- stale README blockerar final reconciliation/release readiness,
- README behöver inte duplicera canonical docs,
- release tag `vX.Y.Z` ger artifactversion `X.Y.Z`,
- hardcoded oberoende releaseversion avvisas när taggen är canonical,
- explicit ecosystem version file får användas bara med definierad synkning/validation.

### Klart när

- instruction/static/e2e regression täcker beteendet,
- alla aktiva runtime-distributioner behåller reglerna,
- full regression passerar.

---

# Fortsättningsplan – miljöbegränsad verifiering och planning handoff

## SB-64 – Deferred environment verification

### Mål

Låt System Builder fortsätta utvecklingsplanen när verifiering inte kan köras enbart på grund av aktuell körmiljö, utan att felaktigt rapportera verifieringen som PASS.

### Regler

Skilj mellan:

- **project failure** – build/test/lint körs och visar ett faktiskt projektfel; blockerar completion och nästa steg,
- **environment-limited verification** – kontrollen kan inte köras färdigt på grund av exempelvis otillgängligt package registry, saknad lokal cache/tooling eller annan runtimebegränsning; kan defereras när riskreglerna tillåter.

Environment-limited verification får endast defereras när:

- System Builder har försökt köra relevant kontroll eller tekniskt likvärdig kontroll,
- evidensen pekar på miljön snarare än projektet,
- ingen verifiering som faktiskt körts visar projektfel,
- kontrollen inte är explicit completion-blocking för risk, migration, säkerhet, data eller deployment,
- defererad kontroll registreras tydligt och återförs till senare verifiering/release readiness.

Ett steg kan då markeras completed med varning/deferred verification och nästa DEV-steg får fortsätta.

### Klart när

- state kan uttrycka deferred environment verification,
- completion/state machine skiljer miljöbegränsning från project failure,
- deferred checks återstår som skuld och får inte rapporteras PASS,
- release readiness kan kräva att release-relevanta deferred checks löses,
- runtimeprojektionerna har samma kritiska regel.

## SB-65 – Planning handoff ZIP före DEV-001

### Mål

Skapa en komplett projekt-ZIP efter planeringsfasen men innan första implementationsteget startar.

### Syfte

Användaren ska kunna göra discovery/spec/arkitektur/plan interaktivt i Chat-läge och sedan använda ZIP-checkpointen som ingång till Work eller annan runtime för exekvering.

### Beteende

Vid CREATE, när planeringen är tillräckligt komplett och nästa action annars skulle vara DEV-001:

- skapa/update minimal canonical project state,
- paketera hela planeringsresultatet som komplett project ZIP,
- verifiera ZIP-integritet,
- sätt next recommended till DEV-001 men implementera inte DEV-001 i samma handoff,
- informera att ZIP:en kan användas för att fortsätta implementationen i annan runtime.

Planning handoff är en workflow-transition/checkpoint, inte ett DEV-steg.

### Klart när

- CREATE/ZIP/state-machine definierar handoffen,
- ZIP innehåller plan, spec/architecture när relevanta, state och övriga planeringsartefakter,
- DEV-001 förblir ej startat,
- resume från handoff ZIP väljer DEV-001.

## SB-66 – Regression coverage

### Mål

Skydda SB-64 och SB-65 över alla aktiva runtimes.

### Minst

- npm/package registry otillgängligt → best effort + deferred warning + tillåt nästa steg,
- faktisk lint/test/build failure → blocker/repair, inte defer,
- security/migration/deployment-critical verifiering kan vara completion-blocking,
- planning complete → handoff ZIP före DEV-001,
- handoff ZIP → resume börjar vid DEV-001,
- planning checkpoint implementerar inte DEV-001 i förtid.

### Klart när

- instruction/static/E2E regression täcker beteendet,
- alla runtimeprojektioner behåller reglerna,
- full regression passerar.

---

# Fortsättningsplan – Playwright/PWA browser verification

## SB-67 – Playwright browser-test fallback för PWA/ZIP

### Mål

Gör browser-testverifiering robust i ZIP/Chat-miljöer där Playwright finns men Chromium/WebKit/browser binaries saknas eller inte kan installeras.

### Regler

När ett projekt använder Playwright eller motsvarande browser-E2E:

- försök köra browserproven i aktuell miljö,
- använd befintlig browserinstallation/cache om den finns,
- om browser binary saknas och inte kan installeras på grund av miljö/network/runtime ska detta klassificeras som **environment-limited verification**, inte project failure,
- kör all övrig tekniskt möjlig verifiering såsom lint, typecheck, unit tests, build och statiska PWA-kontroller,
- registrera browserproven som deferred med tydlig orsak/retry condition,
- tillåt nästa development step när ingen faktisk project failure observerats och riskklassningen tillåter det,
- rapportera aldrig browserproven som PASS om de inte körts.

För GitHub-projekt ska System Builder normalt konfigurera browserprov i GitHub Actions med en Playwright-container eller runner-setup som innehåller browser binaries och matchar projektets `@playwright/test`-version.

För PWA ska browserprov som verifierar exempelvis service worker, offline behavior, routing/installability eller browser storage normalt lösas före release readiness även om utvecklingssteg tilläts fortsätta med deferred verification.

### Klart när

- ZIP/test/GitHub Actions/PWA-reglerna är dokumenterade,
- canonical runtime och Custom GPT innehåller den kritiska fallback-regeln,
- lokal browserbrist blockerar inte planen mekaniskt,
- CI-fallback och releasekrav är tydliga.

## SB-68 – Regression coverage för Playwright/PWA fallback

### Mål

Skydda Playwright/PWA-regeln över alla aktiva runtimes.

### Minst

- Playwright finns men Chromium saknas → deferred warning + fortsätt,
- faktisk browser-test failure → project failure/repair,
- GitHub-projekt → rekommendera/configurera matchande Playwright CI-miljö,
- PWA browserkritiska deferred checks kvarstår till release readiness,
- browserprov får aldrig rapporteras PASS om de inte körts.

### Klart när

- instruction/static/E2E regression täcker beteendet,
- alla aktiva runtime-distributioner behåller reglerna,
- full regression passerar.

---

# Fortsättningsplan – capability-aware execution och companion plugins

## SB-69 – Reconcile current project state

### Mål

Återställ project/work-state till faktisk repository-state efter att PR #11 och PR #12 mergats, och etablera nästa change-serie utan att felaktigt återanvända äldre release-readiness-evidens.

### Omfattning

- ersätt stale next-action som fortfarande pekar på merge av PR #11,
- registrera att fem runtime-distributioner nu är aktiva,
- markera att tidigare v1.3.2 release-readiness-evidens föregår PR #12 och därför inte är aktuell för nuvarande source,
- öppna change-serien `capability-aware-execution`,
- lägg SB-70–SB-75 i canonical development plan,
- ändra inte runtimebeteendet för capability discovery/routing i detta steg.

### Klart när

- `STATUS.md`, `project-status.yaml` och `.system-builder/work-status.yaml` beskriver samma aktiva change-serie,
- projektdefinitionen listar alla fem aktiva runtimes,
- planens totalantal steg är 75,
- gammal merge-åtgärd för PR #11 är borttagen,
- release readiness behandlas som ej aktuell under aktiv utveckling,
- state/schema/CI-relevanta kontroller passerar.

## SB-70 – Capability discovery

### Mål

Inför ett canonical sätt att upptäcka vilka host capabilities som faktiskt finns i den aktuella körningen innan System Builder väljer exekveringsväg.

### Minst

Identifiera när relevant:

- GitHub/repository read/write,
- writable workspace/filesystem,
- code execution,
- persistent project state,
- ZIP/project packaging,
- Agent Workspace,
- PWA Preview,
- Browser Screenshot.

Capability discovery ska utgå från faktisk host/tool availability och inte anta att optional companion plugins finns installerade.

### Klart när

- canonical capability model finns,
- discovery-resultatet kan representeras maskinläsbart,
- saknad optional capability är inte i sig blockerande,
- required capability kan blockera eller degradera operationen ärligt.

## SB-71 – Capability-aware tool routing och execution profiles

### Mål

Definiera hur System Builder väljer konkret execution profile från capability discovery-resultatet.

### Profiler

Minst:

- GitHub-first,
- workspace/Agent Workspace,
- ZIP/local artifact,
- hybrid GitHub + external execution,
- degraded/manual fallback.

### Regler

System Builder äger process och beslut. Externa verktyg äger sin specialiserade execution capability. Routing får inte duplicera specialistfunktionalitet i kärnan.

### Klart när

- samma development step kan routas olika beroende på capabilities,
- GitHub state förblir repository authority när GitHub source mode används,
- fallback är deterministisk,
- saknad plugin bryter inte basfunktionaliteten.

## SB-72 – Agent Workspace-integration

### Mål

Använd Agent Workspace som optional execution backend för isolerad build/test/verification när plugin/capability finns.

### Omfattning

- skapa kortlivad workspace,
- ladda upp/hämta relevant project source,
- verifiera stödda Node/Java-projekt,
- hämta build artifacts när steget kräver det,
- destruera workspace efter användning,
- rapportera faktisk execution evidence,
- i GitHub source mode föredra befintlig eller säkert genererbar GitHub Actions när CI kan utföra required verifiering,
- undvika Agent Workspace-minuter för redundant verifiering som GitHub Actions redan kan göra.

### Klart när

- integrationen är optional,
- GitHub Actions är default för GitHub-repo när repository CI räcker,
- Agent Workspace används i GitHub mode endast när CI saknar required capability eller ett explicit workflowbehov motiverar extra execution-kostnad,
- ingen verifiering simuleras när Agent Workspace saknas,
- fallback till befintlig GitHub/ZIP-verifiering fungerar,
- workspace alltid städas efter användning.

## SB-73 – PWA Preview-integration

### Mål

Använd PWA Preview som optional preview/deployment-evidens för lämpliga statiska webbappar och PWA.

### Omfattning

- publicera byggd statisk artifact när preview är relevant,
- behandla preview som temporär verifierings-/review-evidens,
- undvik PWA Preview för backend/system som inte passar dess kontrakt,
- behåll ordinarie release/deployment readiness separat från preview.

### Klart när

- preview kan skapas från verifierad artifact,
- preview-URL/state registreras som evidens när relevant,
- saknad PWA Preview degraderar utan att bryta utvecklingsflödet.

## SB-74 – Browser Screenshot-integration

### Mål

Använd Browser Screenshot som optional visuell browser-evidens efter att en körbar URL finns.

### Standard

- desktop som default,
- mobil/tablet endast när krav, risk eller användare motiverar det,
- screenshot kompletterar men ersätter inte funktionella browser-test där sådana krävs.

### Klart när

- visuell kontroll kan kopplas till preview/deployed URL,
- evidens skiljs från faktisk funktionell PASS,
- saknad Browser Screenshot är en optional capability, inte project failure.

## SB-75 – Capability-aware degradation och regression coverage

### Mål

Skydda capability discovery, routing och companion-plugin-beteende över aktiva runtimes.

### Scenarier

Minst:

- GitHub + Agent Workspace,
- GitHub utan Agent Workspace,
- ZIP med lokal/code execution,
- OpenAI Plugin med host capabilities,
- OpenAI Plugin utan required execution capability,
- PWA Preview tillgänglig/otillgänglig,
- Browser Screenshot tillgänglig/otillgänglig,
- companion plugins saknas helt men System Builder fungerar fortfarande.

### Klart när

- deterministic/static/E2E regression täcker routing och degradation,
- optional capability saknas utan falskt blockeringsfel,
- required capability-brist rapporteras ärligt,
- ingen unrun verification rapporteras PASS,
- alla aktiva runtime-distributioner behåller canonical invariants.


## SB-76 – GPT Byggaren 1.7.0 och Claude Plugin

Migrera distributionskontraktet utan ändring av System Builders canonical beteende. Bygg och verifiera alla sex aktiva paket och komplett projekt-ZIP, synkronisera runtime-registry och CI, behåll äldre projektspecifika verifierare som historik. Lokal strukturell verifiering är genomförd; GitHub CI och Claude-hosttest återstår innan releasebeslut.

## SB-77 – Uppgradering till GPT Byggaren 1.7.1

Uppgradera originalmotorn, behåll sex aktiva mål och åtta canonical skills. Kontrollera att Claude Plugin får exakt ett extra start-skill, att routingkommandon, manifest och runtime-kontrakt är konsistenta och att start endast finns i Claude Plugin. Kör full migrerad CI inklusive kanonisk lint och paketverifiering. System Builder 1.6.1 är föreslagen releaseversion; värdmiljöacceptans och GitHub CI kvarstår.
