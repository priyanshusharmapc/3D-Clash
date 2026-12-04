---
inclusion: always
---
# Product

3DClash finds clashes between parts of a building (IFC) or machine (STEP) model, asks an AI for real edits that fix them, and proves each edit with geometry before a person sees it.

## Rules we never break
- Never show a fix that has not passed the geometry check (clash gone, required gap kept, nothing new hit).
- Keeping a fix always checks it again on the server before the model changes.
- Every number shown to people is measured by the server, never typed in or written by the AI.
- The template never names a domain, demo or vendor. Duct, beam, conveyor and robot live only in `apps/`.
- API keys and `.env` contents never enter git, logs or chat.

## Where Kiro fits
Kiro builds the project. Kiro users can also fix clashes through `powers/3dclash`, which talks to the server's `/mcp` endpoint.
