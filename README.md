<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Angelo Rogerson Talom Zebaze. Software engineer, testing first.">
</picture>

**I build backends and test them until the claims hold.**

I study Kommunikationsinformatik (B.Sc.) at htw saar and live in Kaiserslautern. I work mostly on backends in Java/Spring, Python and PHP. Each project gets a test suite and a short write-up of what it does and does not prove.

**Open to:** working student roles and a bachelor thesis from early 2027, in backend development or test automation.<br>
**Languages:** French (native) · English (C1) · German (C1)<br>
**Portfolio:** [portfolio-murex-five-26.vercel.app](https://portfolio-murex-five-26.vercel.app/)

&nbsp;

## Selected work

<sub>Each project lists what was measured. Open a project to see the evidence.</sub>

<details>
<summary><b><a href="https://github.com/Angelorogerson/Hobbook">Hobbook</a></b>: find casual sports events nearby, join one or start your own, on a list or a 3D map.<br><code>React</code> <code>TypeScript</code> <code>Node.js</code> <code>MongoDB</code> <code>Playwright</code></summary>

> **Evidence**
> - 224 backend tests, including 50 simultaneous joins
> - 217 frontend tests and 38 end-to-end tests on desktop and a Pixel 7
> - Accessibility checked against WCAG 2.1 AA with axe
>
> [Live](https://hobbook.rogerstalom.workers.dev/) · [Case study](https://portfolio-murex-five-26.vercel.app/projekte/hobbook/)

</details>

<details>
<summary><b><a href="https://workcheck.testseiten.info/">WorkCheck</a></b> <sub>internship project</sub>: guides students from the job ad to the sent application, with AI that does not make things up.<br><code>Laravel 13</code> <code>React 19</code> <code>TypeScript</code> <code>MySQL</code> <code>Mistral AI</code></summary>

> **Evidence**
> - About 3,840 backend tests (Pest) and 147 E2E tests on 4 screen sizes
> - PHPStan level 7, strict TypeScript
> - Golden set of 52 reference cases and 7 fairness pairs for the AI verdict
> - Sole developer, 393 commits in about 10 weeks
>
> Code belongs to the company, so no public repository. The live version is in test mode and needs an invitation code. [Live](https://workcheck.testseiten.info/) · [Case study](https://portfolio-murex-five-26.vercel.app/projekte/workcheck/)

</details>

<details>
<summary><b><a href="https://rhex-website-seven.vercel.app/">rhex</a></b> <sub>private repository</sub>: an Android app that breaks personal goals into doable steps, plans the week and helps you keep going with friends, without pressure.<br><code>Kotlin</code> <code>Jetpack Compose</code> <code>Material 3</code> <code>Firebase</code></summary>

> **Evidence**
> - 264 tests: 157 unit, 103 screenshot and 4 Robolectric
> - Minimum contrast of 4.5 : 1, checked by a test
> - 3 languages (DE, EN, FR), completeness checked by a test
>
> No public repository yet. [Website](https://rhex-website-seven.vercel.app/) · [Case study](https://portfolio-murex-five-26.vercel.app/projekte/rhex/)

</details>

<details>
<summary><b><a href="https://github.com/Angelorogerson/contractlens">ContractLens</a></b>: compares two OpenAPI versions, finds breaking changes and shows which API consumers are affected.<br><code>PHP</code> <code>Laravel</code> <code>React</code> <code>TypeScript</code> <code>Docker</code></summary>

> **Evidence**
> - 18 deterministic rules, backed by 57 fixture cases
> - 558 PHPUnit tests (549 passed, 9 skipped on purpose) and 67 Vitest tests
>
> [Case study and demo video](https://portfolio-murex-five-26.vercel.app/projekte/contractlens/)

</details>

<details>
<summary><b><a href="https://github.com/Angelorogerson/gitv-platform">GitV</a></b>: scans public GitHub repositories for vulnerable npm and PyPI dependencies and explains what to fix first.<br><code>Python</code> <code>FastAPI</code> <code>PostgreSQL</code> <code>React</code> <code>TypeScript</code></summary>

> **Evidence**
> - Same findings as OSV-Scanner on both demo repositories (21/21 and 33/33)
> - 178 pytest test functions, plus Vitest and Playwright
> - Every event is appended to a hash chain, and the report verifies the chain
>
> [Live](https://gitv-platform.onrender.com) · [Case study](https://portfolio-murex-five-26.vercel.app/projekte/gitv/)

</details>

<details>
<summary><b><a href="https://github.com/Angelorogerson/Fehlerfalle">Fehlerfalle</a></b> <sub>in progress</sub>: will measure whether automated tests really catch bugs, using 10 faults that can be switched on in a booking app.<br><code>Java 21</code> <code>Spring Boot</code> <code>PostgreSQL</code> <code>Testcontainers</code></summary>

> **Status**
> - Specification and scaffold are done
> - The 10 faults are described but not built in yet
> - CI runs only a startup test so far

</details>

&nbsp;

## Running right now

<sub>Updated every day by a GitHub Action in this repository. It calls my live demos and lists my latest public commits.</sub>

<p>
<picture>  <source media="(prefers-color-scheme: dark)" srcset="assets/health-dark.svg">  <img src="assets/health-light.svg" width="496" alt="Live checks of my demos"></picture>
<picture>  <source media="(prefers-color-scheme: dark)" srcset="assets/commits-dark.svg">  <img src="assets/commits-light.svg" width="496" alt="My most recent public commits"></picture>
</p>

<!-- status:start --><sub>Last check 2026-12-23 12:16 UTC: portfolio reachable · gitv reachable (cold start) · hobbook reachable</sub><!-- status:end -->

&nbsp;

## Toolbox

| Area | Tools |
|---|---|
| **Backend** | Java · Spring Boot · Python · FastAPI · PHP · Laravel · Node.js |
| **Frontend** | TypeScript · React · Vite · Tailwind CSS |
| **Mobile** | Kotlin · Jetpack Compose · Firebase |
| **Testing** | JUnit 5 · Mockito · pytest · PHPUnit · Pest · Vitest · Playwright · Testcontainers · axe |
| **Data & delivery** | PostgreSQL · MySQL/MariaDB · MongoDB · Docker · GitHub Actions · GitLab CI |

&nbsp;

## How I work

- **Claims need evidence.** A project README says what was tested and how. It also lists the gaps.
- **Tests come with the code.** Unit, integration and end-to-end, chosen by risk, not for a coverage number.
- **AI-assisted, openly.** Where I build with AI support, the repository says so.

&nbsp;

<sub>Recently: internship at RobotSpaceship, Mainz (10/2026 – 12/2026), where I built WorkCheck.</sub>
