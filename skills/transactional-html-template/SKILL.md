---
name: transactional-html-template
description: "Design service-only, responsive transactional email templates for receipts, password reset, sign-in, alerts, invoices and status updates."
---

# Transactional HTML templates

## Workflow

Identify the service event and required information; put the main status and action before detail. Keep marketing, upsells, ads, referral offers and sponsor links out unless the user explicitly asks to review a distinct mixed-purpose message. In that case, separate it and flag policy/consent review rather than treating it as transactional by default.

Use minimum data. Do not request real passwords, verification codes, signed URLs, card numbers, or recipient records. Create generic placeholders for expiration, support URL, event time/timezone and masked reference. A reset/sign-in template should include why the message was sent, what to do if it was unexpected, and a safe fallback supplied by the operator. Supply equivalent plain text and clearly mark unresolved dynamic or security-sensitive values. Do not promise legal compliance or deliverability.

Never sign up, post, upload, call an API or send on the user’s behalf. Keep approvals, assumptions, placeholder values and test limitations explicit.
