# Email HTML QA matrix

| Check | Evidence or expected behavior |
| --- | --- |
| Static structure | Complete HTML and language; balanced presentation tables; meaningful headings, labels and CTA; no script/forms/iframes |
| Placeholder coverage | Every slot documented; long and absent data use explicitly defined fallback; no unverified provider merge tags |
| Links and images | HTTPS destination placeholders resolved; images have approved origin, usable alt and widths; CTA understandable with images disabled |
| Layout | One-column fallback stays readable without media queries; narrow and wide viewport, zoom and long translations are covered |
| Appearance | Readable contrasts in light mode; inspect dark-mode behavior instead of promising color fidelity across clients |
| Accessible reading | Source order follows visual hierarchy; ordinary reading or screen-reader checks recorded where actually tested |
| Target inboxes | Gmail desktop/mobile, Apple Mail/iOS, Outlook web/new/classic as relevant; list tested clients and rendering gaps |
| Import/export | Confirm full document vs fragment editor; provider mapping, sender identity and newsletter unsubscribe handling; verify plain text |
| Delivery boundary | A draft can be statically valid without being ready to send. No delivery, inbox preview, link check or import is implied by test success |

Prioritize blockers over polish. Never automatically visit reset, signed,
unsubscribe or tracking URLs. If a test email is needed, document how the sender
can test via their selected provider; these skills do not send it.
