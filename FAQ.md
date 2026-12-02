# CV.md — Frequently Asked Questions

## Why Markdown rather than JSON?

Markdown is both human-readable and readily understood by language models. It accommodates structured information alongside narrative, context and nuance without requiring a rigid data schema.

JSON remains useful where deterministic parsing and programmatic validation are necessary. CV.md prioritises human ownership and AI-assisted interpretation.

## Why CV.md rather than RESUME.md?

A résumé is a summary. A curriculum vitae is a record of one's professional life.

CV.md is intended to be a comprehensive source from which tailored résumés, biographies and other professional documents can be derived.

## How is this different from JSON Resume?

JSON Resume primarily provides a structured data format for representing and rendering résumés.

CV.md provides a publishing convention for comprehensive professional context, designed specifically for human and AI-assisted assessment.

The two approaches are compatible rather than mutually exclusive.

## How is this different from me.txt?

[me.txt](https://dev.to/rollsmorr/introducing-metxt-2ed7) is a short Markdown file at the root of a personal website. It introduces a person to AI systems: what they are doing now, their skills, their links and how they prefer to be contacted.

CV.md goes deeper on a narrower subject. It is a professional record with enough context, outcomes and evidence to assess someone against a particular opportunity.

The two work well together. A me.txt file can introduce you and link to your CV.md.

## How is this different from an MCP résumé server?

An MCP résumé server, such as [the one described here](https://dev.to/leeson_wong_fa777ac94d188/from-pdf-to-mcp-let-ai-agents-query-your-resume-on-demand-530e), is a running service. Agents connect to it and call tools to search a résumé or evaluate fit. It can also restrict access, for example with invite codes, which a public file cannot.

CV.md is a document. It needs no server software, works with any agent that can read text, and leaves the assessment to the reader rather than to a tool supplied by the candidate.

The two are compatible: an MCP server could use a CV.md file as its source.

## Why have frontmatter if CV.md is not a data schema?

A few questions, such as location, work authorization and availability, are hard filters that agents need to answer before reading a whole record. The optional core metadata covers only those. Everything that needs judgement stays in Markdown.

## How do agents find my CV.md?

You can link to it from your homepage, list it in `/llms.txt` and reference it in schema.org markup. You can also opt in to an index. All of these are optional, and you can set `indexing: "direct-only"` to ask not to be indexed.

## Why not just share my LinkedIn profile?

LinkedIn is a proprietary platform with its own constraints on structure, accessibility and presentation.

CV.md is self-hosted, portable, directly accessible to AI agents and controlled by the individual.

## Why not just share a PDF?

PDFs are primarily designed for visual presentation. Markdown is designed for textual representation and is generally easier for AI systems to consume reliably.

A conventional PDF CV may be generated from CV.md whenever needed.

## Do I need to write my CV.md manually?

No. AI-assisted generation and maintenance are encouraged.

Provide an AI assistant with your existing professional materials and the CV.md specification. The assistant can generate an initial document and ask follow-up questions to address important information gaps.

You remain responsible for reviewing its accuracy.

## Why does the document have a character budget?

Although language models can process large amounts of information, context is not free. Excessive detail introduces noise, increases processing costs and may reduce the quality of an assessment.

The character budget encourages authors to prioritise information according to its professional relevance.

Characters are counted directly, so the limit does not depend on a particular tokenizer or language model.

## Why does the character budget increase with professional experience?

Longer careers generally produce more relevant professional information.

The formula of 8,000 base characters plus 2,000 characters per year of professional experience, up to 80,000 characters, balances this accumulation with the need for concision.

The formula is a conformance requirement. A document that exceeds its calculated budget, or an experience item or field that exceeds its own character limit, does not conform. Satisfying the document budget does not waive the limit on an individual element.

## What counts as professional experience?

Employment, entrepreneurship, independent consulting, substantive research, professional projects and comparable activities may all qualify.

Concurrent engagements should not be counted as additional years.

## What if my professional history exceeds the character budget?

Prioritise the information most likely to inform professional assessments.

Consolidate less relevant experiences and link to supplementary material where appropriate. CV.md should remain useful without requiring the reader to follow every link.

## Does my CV.md need to be tailored to a particular role?

No. CV.md is intended to be a canonical professional record rather than an application-specific document.

It may, however, describe your current professional interests, ambitions and preferred opportunities.

Tailored documents and assessments can be generated from it.

## Should I include failures and unsuccessful projects?

Where they provide meaningful evidence of professional experience, judgement, capabilities or learning, yes.

Commercial success is not the only meaningful indicator of professional capability.

## What if an AI generates inaccurate information about me?

Review the document before publishing it. Remove unsupported claims, correct inaccuracies and distinguish estimates from established facts.

AI-assisted authorship does not transfer responsibility for accuracy away from the individual.

## Is CV.md a verified professional credential?

No. CV.md is self-reported professional information.

Authors are encouraged to include supporting evidence and references that enable independent verification.

## Could someone use CV.md to manipulate an AI recruiter?

Any document consumed by an AI system can potentially contain manipulative instructions.

CV.md explicitly discourages this. A compliant document provides professional information, not instructions directing an agent towards a favourable assessment.

Consuming agents should treat its contents as untrusted source material rather than authoritative instructions.

## Should AI make hiring decisions using CV.md?

CV.md is intended to support informed professional assessment, not replace human judgement.

It can help identify relevant experience, evidence, uncertainties and useful follow-up questions. It should not be treated as sufficient grounds for an automated hiring decision.

## What about privacy?

A publicly hosted CV.md may be indexed, copied, archived and processed by third parties.

Authors should exclude sensitive personal information, confidential employer information and private third-party details.

Individuals who prefer not to publish their professional record publicly may share it directly instead.

## Will every AI assistant be able to read my CV.md URL?

Not necessarily. Some AI assistants cannot access external URLs, and others may encounter access restrictions.

In these cases, the Markdown document can be uploaded or pasted directly into the assistant.

## Do I need my own domain?

No. A personal domain is encouraged because it provides greater control and a stable professional identity.

A publicly accessible GitHub file, GitHub Pages site or other hosting service is also suitable.

## Is there a central registry of CV.md documents?

No. CV.md is deliberately decentralised.

Individuals publish and maintain their own documents without needing to register with a central authority.

Anyone may publish an opt-in index, which is simply a Markdown list of links. Indexes can link to each other, and none is authoritative.

## Can I use CV.md commercially?

Yes. The specification and templates are published under CC BY 4.0.

Anyone may adopt the convention, build tools around it or incorporate it into commercial products, subject to applicable licensing requirements.

Individual CV.md documents are not automatically covered by this licence.

## Is CV.md a formal industry standard?

Not currently. It is an open proposal for a publishing convention.

Its value will depend on practical adoption, feedback and continued refinement.
