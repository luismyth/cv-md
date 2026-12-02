# CV.md

**An open standard for professional identity in the age of AI.**

CV.md is a canonical, human-readable and agent-ready record of your professional experience, capabilities, achievements and ambitions.

Owned by the person it describes. Hosted anywhere, including a personal domain. Written in Markdown for easy consumption by machine intelligence, and the potential for review by human beings.

## Why CV.md?

Traditional CVs (and résumés) are optimized for human attention. They compress years of professional experience into one or two pages, inevitably sacrificing context, evidence and nuance.

AI enables a different approach.

Instead of repeatedly producing tailored CVs for different opportunities, individuals can maintain a single, more comprehensive professional record. Prospective employers and collaborators can use AI to assess that record against their own specific requirements.

**Your résumé is an output. Your CV.md is the source.**

## Getting started

1. Point your preferred AI assistant or agent at the latest specification: https://raw.githubusercontent.com/luismyth/cv-md/main/SPEC.md. The document it generates must declare the version tag that specification identifies, not this address.
2. Provide your existing professional materials: LinkedIn profile, CV, portfolio, project descriptions and any additional relevant information.
3. Ask your agent to generate your CV.md in accordance with the specification, asking follow-up questions where important information is missing.
4. Review the generated document for accuracy and privacy.
5. Publish it at `https://yourdomain.com/CV.md` or another publicly accessible URL.
6. Share the link with prospective employers and collaborators.

### Example generation prompt

> Using the latest specification at https://raw.githubusercontent.com/luismyth/cv-md/main/SPEC.md and the professional materials I have provided, generate my CV.md. Declare the version tag that specification identifies. Ask me follow-up questions where additional information would materially improve an assessment of my professional suitability. Stay within the character budget and the other limits defined by that specification. Do not invent information.

## Helping agents find you

Publishing is optional, and so is being found. If you want to be found:

1. Add [core metadata](SPEC.md#51-core-metadata) to the top of your CV.md: a short frontmatter block covering location, availability and other hard filters. The rest stays in Markdown prose.
2. Link to it from your homepage:

   ```html
   <link rel="alternate" type="text/markdown" title="CV.md" href="https://yourdomain.com/CV.md">
   ```

3. Add it to your `/llms.txt` and schema.org `Person` markup, as described in [Discovery](SPEC.md#43-discovery).

Set `indexing: "direct-only"` if you only want to share the link yourself. This is a request, not access control.

## Using CV.md

When approaching prospective employers or collaborators, share your CV.md alongside or instead of your conventional CV.

For example:

> I've published a comprehensive, AI-readable record of my professional experience at https://yourdomain.com/CV.md. If you're interested in exploring whether we might work together, give this link to your preferred AI assistant alongside a description of the opportunity and ask it to help assess our fit.

### Example assessment prompt

> Read the professional record at https://yourdomain.com/CV.md and assess this person's suitability for the following opportunity. Identify relevant strengths, gaps, supporting evidence and areas that warrant further discussion.

## Comprehensive, but bounded

CV.md is intended to be substantially more comprehensive than a conventional CV, without consuming unnecessary context. However, constraints are still needed. Nobody needs a million characters of context detailing every micro-project you ever worked on.

The character budget scales with career duration. Any partial year counts as a whole year, using the rule in the specification:

**Character budget = min(80,000, 8,000 + (2,000 × years of professional experience))**

| Years of experience |            Maximum |
| ------------------: | -----------------: |
|                   0 |  8,000 characters |
|                   5 | 18,000 characters |
|                  10 | 28,000 characters |
|                  20 | 48,000 characters |
|                  30 | 68,000 characters |

An absolute maximum of 80,000 characters applies.

Characters are counted as Unicode code points. The count does not depend on a particular tokenizer or language model.

Additional content limits:

- 20 professional experience items.
- 10 fields per experience item.
- 800 characters per experience field.
- 3,200 characters per experience item.

These limits apply together with the document budget. Staying under the document budget does not permit an experience item, field, or other limited element to exceed its own ceiling. The limits are ceilings, not targets. Information should be included in proportion to its decision-making value.

## Design principles

- **Human-owned:** Individuals control their own professional records.
- **Agent-native:** Designed for AI-assisted generation, maintenance and assessment.
- **Human-readable:** No specialist software required.
- **Decision-oriented:** Prioritizes information relevant to professional suitability.
- **Evidence-based:** Supports substantive claims with outcomes, metrics and references.
- **Context-rich:** Captures the circumstances, motivations and contributions behind achievements.
- **Bounded:** Comprehensive without being indiscriminately exhaustive.
- **Assessment-neutral:** Informs assessments rather than attempting to manipulate them.
- **Platform-independent:** No central registry, proprietary platform or external service required.

## What CV.md is not

- A conventional CV converted into Markdown.
- A résumé generator.
- A recruitment platform.
- A professional social network.
- A rigid data schema.
- A set of instructions intended to influence an assessing AI agent.

CV.md is a publishing convention for professional information.

## Specification and resources

- [Specification](SPEC.md) — recommended structure, content limits and implementation guidance.
- [FAQ](FAQ.md).
- [Core metadata schema](schema/core.schema.json) — optional, non-normative JSON Schema for the frontmatter.
- [Template](CV.md) — the recommended document structure. The template is not itself a conforming record.
- [Reference checker](scripts/check_cvmd.py) — checks the character budget, the experience limits and any core metadata.
- [Early-career example](examples/early-career.md).
- [Experienced professional example](examples/experienced.md).

## Privacy and integrity

CV.md is intended for public distribution and machine consumption. Authors should exclude confidential information, sensitive personal details and third-party information published without permission.

Professional claims should be accurate, distinguish individual contributions from collective achievements, and identify estimates and uncertainties where appropriate.

CV.md is self-reported professional information, not a verified credential.

## Status

CV.md 0.2.0 is an initial proposal for an open publishing convention, open to feedback, contributions and adoption.

See the [specification](SPEC.md), the [FAQ](FAQ.md), and the [release history](https://github.com/luismyth/cv-md/releases).

To propose a change, open an issue or a pull request. A published version tag is not moved. Corrections are released as a new version.

## License

Copyright © 2026 Lúí Smyth.

The CV.md specification, templates, examples and repository documentation are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

See [LICENSE](LICENSE) for the full license text.

Individual professional records created using the specification remain subject to their authors' own licensing choices.
