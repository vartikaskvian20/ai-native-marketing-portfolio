# LinkedIn Editorial Agent — India & UK

**Portfolio case study | Avekshaa Technologies | B2B technology / BFSI**

## Overview

I created an AI-assisted LinkedIn content agent to support the company page's editorial programme. The workflow helped develop posts that went live on Avekshaa Technologies' company LinkedIn profile every **Tuesday and Thursday**, with content designed for audiences in both **India and the UK**.

The project combined editorial planning, audience-aware content generation and a review-led publishing workflow. It was designed to make company-page communication more consistent while keeping the messaging relevant to two markets.

> This case study describes work I carried out at Avekshaa. The materials in this repository are a privacy-safe portfolio reconstruction of the approach, not the original internal agent, company credentials, unpublished content or publishing system.

## The marketing problem

A B2B technology brand communicating with banking and financial-services leaders across two markets needs more than a steady stream of posts. Content must:

- Maintain a predictable publishing rhythm.
- Address the priorities and context of India- and UK-based audiences.
- Speak to senior decision-makers such as CIOs, CTOs and technology/business leaders.
- Translate complex themes into clear, useful thought leadership.
- Keep the company voice consistent without making every post sound identical.

## What I built

An AI-assisted editorial workflow with five stages:

1. **Plan:** organise topics against a Tuesday/Thursday publishing cadence.
2. **Brief:** define the audience, market, objective, key message and evidence required.
3. **Generate:** draft a LinkedIn post in the brand's B2B thought-leadership voice.
4. **Review:** check factual accuracy, market relevance, tone, clarity and claims before approval.
5. **Publish and learn:** move approved content into the company's publishing process and use engagement observations to inform future briefs.

The agent supported content creation; human review remained an essential control before publication.

## India and UK audience adaptation

The workflow treated India and the UK as distinct audience contexts rather than simply changing spelling.

| Dimension | India audience | UK audience |
|---|---|---|
| Context | Indian banking and financial-services ecosystem | UK banking and financial-services ecosystem |
| Relevance check | Local operating context, terminology and examples | UK terminology, regulatory context and market expectations |
| Language | Indian English where appropriate | British English where appropriate |
| Editorial test | Does the post feel relevant to a decision-maker in India? | Does the post feel relevant to a decision-maker in the UK? |

The market version should only include regulatory or market-specific statements when they have been checked against reliable, current sources. The agent must never invent local statistics, regulations, customer examples or proof points.

## Editorial themes

Example themes suitable for a B2B technology and BFSI audience:

- Technology resilience and operational resilience
- Technical debt and its business impact
- Reliability, service levels and customer experience
- Modernisation of banking technology
- Risk, governance and technology leadership
- The relationship between technology performance and business outcomes

These are illustrative content pillars, not a claim that every theme appeared in the published calendar.

## Operating rhythm

| Day | Editorial role | Workflow |
|---|---|---|
| Tuesday | Insight / point of view | Draft, localise, review and publish approved post |
| Thursday | Practical perspective / business implication | Draft, localise, review and publish approved post |

The cadence describes the programme you operated. Exact post times, performance metrics and internal approval arrangements are not included because they have not been supplied for this public portfolio.

## Agent workflow

```text
Topic / campaign brief
        |
        v
Audience + market selection (India / UK)
        |
        v
Post brief (objective, insight, evidence, CTA)
        |
        v
AI-assisted LinkedIn draft
        |
        v
Human review: facts, tone, localisation, claims
        |
        v
Approval
        |
        v
Tuesday / Thursday publishing workflow
        |
        v
Engagement observations -> next editorial brief
```

## Guardrails

- No confidential company, client, prospect or campaign information in public examples.
- No invented statistics, customer outcomes, testimonials or regulatory claims.
- No publication without human approval.
- Market-specific references require source verification.
- The agent should flag uncertain claims instead of filling gaps.
- Brand voice and audience relevance take priority over generic AI phrasing.

## Portfolio demonstration

This folder includes:
- `agent_prompt.md`: reusable system brief for the editorial agent.
- `sample_content_calendar.csv`: fictional sample calendar showing the twice-weekly rhythm and market targeting.
- `review_checklist.md`: a human quality-assurance checklist.

These are reconstructed demonstration assets. They do not contain Avekshaa's original internal prompts or actual unpublished posts.

## What this project demonstrates

- AI-assisted content operations
- B2B thought-leadership strategy
- Editorial planning and workflow design
- Audience segmentation and market localisation
- Human-in-the-loop AI governance
- Communication to senior BFSI and technology stakeholders

## Suggested next iteration

Connect the workflow to an approved content repository and reporting source, add structured feedback from post performance, and test whether topic, format and market-level insights can improve future briefs. Any direct publishing integration should use authorised platform access and explicit approval controls.
