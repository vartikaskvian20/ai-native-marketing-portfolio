# AI SEO & Content Intelligence Agent

**Status: Workflow blueprint / proposed portfolio build**

## Problem
SEO research, search-intent analysis, content briefs and editorial QA often happen across disconnected tools. This project specifies a human-reviewed workflow to make the process more consistent.

## Proposed workflow
1. Accept topic, audience, product context and geography.
2. Organise keyword and search-intent inputs supplied by the user.
3. Produce an evidence-aware content brief and outline.
4. Draft metadata and internal-link suggestions.
5. Flag claims that need source verification and route the draft to a human editor.

## Example
Topic: operational resilience for retail banks. Audience: CIOs, CTOs and technology leaders. Goal: an educational B2B article.

## Guardrails
Do not invent search volumes, rankings, citations or regulatory claims. Live metrics must come from an approved source and be timestamped. A human editor approves publication.

## Suggested stack
Python · LLM API · Search Console export or approved SEO data source · optional n8n orchestration.

## Evaluation
Brief completeness, factual-error rate, editorial acceptance, time saved per brief and post-publication performance.

This repository documents a proposed build; it is not evidence of a deployed production agent.
