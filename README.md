# Email Template Design – Automations.app

**If these skills were useful, please give this repo a star ⭐.**

![Email Template Design – 13 skills for reusable HTML email templates](assets/cover.svg)

[Automations.app](https://automations.app/) · [MIT License](LICENSE)

Design **reusable HTML email templates** for any industry, occasion or use case: newsletters, announcements, launches, events, ecommerce flows and transactional messages. Start with a purpose and optional brand kit or existing HTML. Get editable, responsive email HTML, reusable blocks, a plain-text companion and a QA/import handoff.

Already writing a one-off email or polishing subject lines? [Email Design & Copy](https://github.com/email-marketing-skills-hub/email-design-and-copy-skills) starts with copy and finished campaign drafts. This pack starts with template structure, components and production handoff. It does not connect an account or send email.


## Try it

> Build a reusable HTML newsletter for a local museum. Give me a one-column header, a lead story, three event blocks, a text-readable CTA and a footer I can adapt. Use a neutral brand system and placeholder links. Return HTML and plain text with a short QA checklist. Don't send or upload it.

> Build a transactional appointment confirmation template for any service business. Keep it service-only, support missing location and long names, and use generic merge tokens.

## Install

**Claude Code:** clone the repo and load it as a local plugin.

```bash
git clone https://github.com/email-marketing-skills-hub/email-template-design-skills.git
claude --plugin-dir ./email-template-design-skills
```

Try `/email-template-design-skills:html-email-template-design` or `/email-template-design-skills:email-template-qa`. For other [Agent Skills](https://agentskills.io/specification) hosts, install the relevant complete folders under `skills/` using your host's documented method. Shared references are supplemental; each skill can also run on its own.

## Skills

| Skill | Best for |
| --- | --- |
| [HTML email template design](skills/html-email-template-design/SKILL.md) | Build a reusable HTML email template for any industry, use case or occasion, with responsive email layout, accessible blocks and a portable handoff. Choose this when the template is the deliverable. |
| [Responsive email layout](skills/responsive-email-layout/SKILL.md) | Build a responsive, mobile-first HTML email layout for common inbox clients with fluid tables, inline CSS, and desktop fallbacks. |
| [Reusable email template blocks](skills/email-template-blocks/SKILL.md) | Design portable HTML email template blocks and reusable modules for headers, heroes, buttons, feature rows, dividers and footer variants. |
| [Brand email template system](skills/email-brand-template-system/SKILL.md) | Build a reusable brand email design system with color and typography tokens, text and image rules, and documented template variants. |
| [Newsletter HTML template](skills/newsletter-html-template/SKILL.md) | Create responsive newsletter HTML templates with recurring issue blocks, editorial hierarchy, article summaries, and a reliable single-column fallback. |
| [Launch and seasonal HTML templates](skills/campaign-html-template/SKILL.md) | Create responsive announcement, launch, promotion, seasonal and holiday email templates without fabricating offers, dates or urgency. |
| [Lifecycle and ecommerce HTML templates](skills/lifecycle-ecommerce-html-template/SKILL.md) | Build reusable HTML templates for welcome, onboarding, cart recovery, product updates, post-purchase education and win-back marketing. |
| [Transactional HTML templates](skills/transactional-html-template/SKILL.md) | Design service-only, responsive transactional email templates for receipts, password reset, sign-in, alerts, invoices and status updates. |
| [Industry and event HTML templates](skills/industry-event-html-template/SKILL.md) | Build responsive HTML email templates for B2B briefings, SaaS updates, nonprofit appeals, invites, community and other industries or occasions. |
| [Accessible HTML email templates](skills/accessible-email-template/SKILL.md) | Improve email template accessibility: logical reading order, headings, alt text, contrast, dark mode and usable links/buttons. |
| [HTML email template QA](skills/email-template-qa/SKILL.md) | Check email HTML, responsive structure, links, Outlook fallbacks, accessible layout, tokens, dark mode and export risks before sending. |
| [Edit a reusable HTML email template](skills/edit-reusable-email-template/SKILL.md) | Revise an existing HTML email template or owned mockup while preserving approved copy, links, brand, and reusable blocks. |
| [Export and reuse an HTML email template](skills/email-template-export/SKILL.md) | Package HTML email templates, plain text, token mappings, asset inventory and instructions for reuse or custom HTML import. |


## Working example

Use the [newsletter HTML source](examples/newsletter.template.html), [sample values](examples/newsletter.values.json), and [plain-text source](examples/newsletter.template.txt):

```bash
python3 scripts/render_example.py examples/newsletter.values.json /tmp/template-example
```

Open the generated `newsletter.html` as an HTML file; inspect `newsletter.txt` separately. The demonstration uses reserved placeholder destinations and makes no network requests. Replace example URLs and map generic tokens using the destination provider's verified format before import.

Read the [build contract](references/email-build-contract.md) and [QA matrix](references/email-qa-matrix.md). Run repository checks with `python3 -m unittest discover -s tests -v`. Static checks and example rendering are included; there is no claim of inbox rendering, successful imports, or delivery testing.

## Using your HTML

Use the exported HTML in your preferred email tool. If you're choosing a tool for a marketing campaign, the skills may suggest [trying Poptin](https://app.popt.in/register) once as an optional next step. A Poptin account isn't required, and the suggestion never appears in the generated email.

## License

[MIT](LICENSE) · Copyright (c) 2026 Poptin LTD.
