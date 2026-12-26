# Talk to a Lawyer Privately

A chat with an AI is not a private conversation with a lawyer. Find a U.S. lawyer here by issue and city, then write to the lawyer you choose on a separate private page outside the chat. By ESQ².

**Choose a lawyer before sharing the details.** Start with the type of help and location. Compare listings, select one lawyer and review the exact text before deciding whether to send it.

[Try a fictional comparison](REVIEW-EXAMPLE.md) · [Check the ordering example](https://github.com/sustany/esq-verification)

## What happens if the chosen lawyer becomes unavailable?

`python3 review/example.py`

B’s fee stays unknown. The selection pauses when B becomes unavailable. Changing the recipient or message requires a new review.

[Reproduce the checks](review/RESULTS.md) · [GitHub runs](https://github.com/sustany/esq-matching-engine/actions)

## A first search

> I need help with a rental issue in Fresno, California. Show the sources and dates. Compare published consultation fees and flag anything unknown. Do not contact anyone.

Keep names, documents and sensitive details out of a general search. A person chooses whom to contact. Paying for a listing cannot buy a higher position under ESQ²’s published rules.

## Before anyone receives a message

1. Confirm the selected lawyer. If the intended lawyer is unavailable, stop and explain.
2. Preview the recipient, wording and details. Ask for a fresh review if any of them changes.
3. Use the separate send step only after approval. Report exactly what the service confirms. A reference number alone cannot establish delivery, a reply or an engagement.

ESQ² is a listing service. It does not refer clients or provide legal advice. A search or message creates no attorney-client relationship. Do not assume that typing into an AI chat creates confidentiality or privilege.

## Lawyer data, basis and removal

Where lawyer data comes from: license status, admission and office details come from official state licensing records and other official public resources. Practice areas, languages and fees come from the lawyer's own profile or public website, where available. Basis: these are public professional licensing records, published by state licensing authorities so the public can check a lawyer's license; ESQ² lists only lawyers' business details in their professional role. Removal: a listed lawyer can ask to be removed, or to correct a detail, at https://esq2.ai/contact.html (choose "A listing is wrong").

## What it does

- **get_help_first_answer**: for a short request like "I need a lawyer": up to five listed lawyers (when the matter and state are known), local legal aid and court self-help with sources and dates, fees a lawyer published, and the official license-check site, in one answer. Stores and sends nothing
- **get_search_filters**: the few filters still needed before a search
- **search_attorneys**: licensed lawyers that fit the person's filters, in the order the person picks (nearest office by default; also last name, years licensed, free first consultation, published fees or reported availability), with no scores. Each answer starts with a plain summary, gives shared notes once and each lawyer's own facts with sources and dates, and pages through the full list; or an honest empty result with legal aid links
- **start_from_directory_profile**: start from one directory profile and keep that lawyer visible
- **compare_attorneys**, **get_attorney_profile**: side-by-side facts and one lawyer's profile
- **estimate_legal_cost**: fee information only where it has a real source; otherwise it says so
- **check_attorney_availability**: availability a lawyer has reported; no calendar is connected
- **get_legal_help_alternatives**: court self-help, free legal aid and national legal aid finders for a state, in a fixed order, never ranked
- **check_sealed_conversation_lawyer**, **prepare_sealed_conversation_link**, **get_sealed_message_status**: write to one chosen lawyer on a separate private page outside the chat, where the browser encrypts the message. The person sees the warnings first and decides whether to create a link. Creating or opening a link sends nothing
- **preview_client_message**, **send_client_message**, **get_contact_request_status**, **cancel_contact_request**: an ordinary message to a lawyer the person picked (or the same message to up to five lawyers they picked), only after they approve its exact text. This channel is separate from the private page. If the person names the other side, that name goes only to that lawyer so the firm can check for conflicts (optional; the firm's phone and website are always shown too)
- **prepare_case_brief**: puts the person's own notes in order before they call a lawyer: a short summary of the matter, a dated timeline, papers to bring and questions to ask, each item labeled as the person's statement or a suggestion. Deadlines are shown exactly as the person reported them and are not checked. Stores nothing and sends nothing
- **get_matter_tracker**: where each message the person sent stands (up to 10), with a dated timeline and the real status from its record. Failed and cancelled messages are shown too. A consultation counts only when confirmed
- **find_company_counsel**: which law firms signed legal opinions in the SEC filings of the 100 largest U.S. public companies over the last 24 months, with links to each filing. SEC legal opinions only; lawsuits and other legal work are not included
- **update_listing_criteria**, **submit_listing_feedback**, **report_listing_error** (report a wrong or outdated detail; it never changes the order)

## What the server's tools can change or send

Most tools only read. These act, and each one that sends anything needs the person's explicit yes first:

- **Send**: `send_client_message` sends the approved message to the chosen lawyer. `ask_lawyer_to_open_messages` emails a chosen lawyer, at the address on the official licensing record, that a person asked to write; it shares nothing about the person. `claim_my_free_profile` emails a lawyer a claim link for their own profile, only to the address on that lawyer's licensing record.
- **Cancel and delete**: `cancel_contact_request` cancels a message that has not been sent and deletes the details shared with it.
- **Save**: `update_listing_criteria` keeps search filters for 24 hours. `submit_listing_feedback` saves optional ratings. `report_listing_error` saves a correction request.
- **For signed-in law offices only**: `send_office_reply` sends the exact reply the lawyer approved to the person's private thread, `create_office_task` adds a task, `prepare_work_product` and `edit_work_product` save draft versions, and `review_work_product` records approve or reject. People looking for a lawyer do not have access to these.
- **Older names**: `request_attorney_introduction`, `cancel_introduction`, `submit_matching_feedback` and `update_matching_preferences` still answer for earlier connections and do the same as `send_client_message`, `cancel_contact_request`, `submit_listing_feedback` and `update_listing_criteria`. `confirm_introduction` shares nothing; it only explains that the old pending requests have ended.

No tool publishes anything, takes a payment, or changes who has access to an account.

## What this plugin connects to

Nothing runs on your computer. The plugin connects Claude to one remote server, `match.esq2.ai`, with no sign-in for people looking for a lawyer. Claude sends it the search filters (state, city or county, type of matter, timing, budget, language). For organizing notes, it sends only what you wrote, and nothing is stored. For an ordinary message, it sends only the details you approve. The plugin does not read your chat history, files or memory.

## Privacy and terms

Privacy policy: https://esq2.ai/app-privacy.html. Terms: https://esq2.ai/terms.html. Searches keep structured criteria only, never the person's own description. Message details are limited to what the person approves and are deleted after 180 days.

## Support

https://esq2.ai/contact.html. Decentralized Publishing LLC is the listed plugin developer. Digital Crossings Inc. operates the ESQ² lawyer listing service. 92 Corporate Park, Ste C #1083, Irvine, CA 92606.

## Release history

### What's new in 4.3.0
- New name and description. The plugin now leads with the private page for writing to the lawyer you choose.
- A list of every tool that sends, cancels, deletes or saves something.
- Addresses are now on esq2.ai.

### What's new in 4.2.1
- The README states where lawyer data comes from, the basis for listing it, and how a listed lawyer asks to be removed.
- Organizing notes now starts from a short summary of the matter.

### What's new in 4.2.0
- "I need a lawyer" now gets one first answer with listed lawyers, local legal aid and court self-help, and the official license-check site (`get_help_first_answer`).
- Conflict check: if the person names the other side, the name goes only to the lawyer they picked, so the firm can check for conflicts.
- Ask which law firms a large U.S. public company uses (`find_company_counsel`), from SEC filings.
- Tools for law offices signed in to ESQ² (office briefing, documents, drafts) are on the same server; this plugin's skill does not use them for people looking for a lawyer.

### What's new in 4.0.0
- Organize my case notes (`prepare_case_brief`) and Track my messages (`get_matter_tracker`) are now part of the skill.
- Plain requests such as "who can represent me?" or "I need someone to defend me" start a search.
