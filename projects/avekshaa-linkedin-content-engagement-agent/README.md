# Avekshaa LinkedIn Content & Engagement Agent

A portfolio prototype for AI-assisted B2B/BFSI LinkedIn marketing operations, grounded in Avekshaa's public content and the user-provided brand manual.

## Capabilities
- Draft captions in Avekshaa's editorial voice.
- Separate India, UK and global market narratives.
- Check copy against brand and factuality rules.
- Identify CEO posts suitable for reposting or repurposing.
- Draft context-rich repost commentary and substantive comments.
- Build a human-reviewed engagement queue for likes, comments, reposts and replies.

## Files
- [`skills.md`](skills.md): agent instructions, brand rules, editorial workflow, engagement safety and quality checklist.
- [`missing-caption-drafts.md`](missing-caption-drafts.md): new drafts for the two public posts whose captions were not returned.
- [`ceo-amplification-playbook.md`](ceo-amplification-playbook.md): CEO content themes and suggested amplification.
- [`source-evidence.md`](source-evidence.md): retrieval snapshot and source links.

## Data and limitations
The company feed returned 47 records in the initial retrieval page, including company posts and employee posts/reposts. One company-page post (8 November 2026) had no recoverable caption. The CEO profile feed returned 28 records; one CEO post (23 June 2026) had no recoverable caption. Drafts for these image-only posts are labelled as new suggestions and need visual review.

Firecrawl was used for read-only retrieval of public LinkedIn content. This project does not automatically like, comment, repost, follow, message or publish. All actions require human approval. No private account data, credentials, client lists or internal analytics are included.
