# Personal data protection

Technical guidance that applies across countries, not legal advice. The principles are similar in many privacy laws, but definitions, deadlines, and penalties differ.

## 1. Determine which rules apply

Ask or find out:
- Which countries are the product's users in, and where is the business entity? Rules often follow the user's location, not the server's.
- Does the field have its own rules, such as health, finance, education, or services for children?
- Does data move between countries, including to cloud services, analytics, and AI providers?

Then read the official source for that jurisdiction. Do not state deadlines, fines, or obligations from memory; cite the source and the date checked. If the product serves many regions, design for the strictest rule and make the differences configuration. Refer compliance decisions to a local lawyer.

## 2. Map the data

For every column, file, and log that contains personal data, record: type, purpose, legal basis, location, who has access, external recipients, and retention period. Data without a clear purpose is not collected.

**Handle more strictly**: health, biometrics, genetics, children's data, finances, government identity numbers, precise location, beliefs, sexual orientation, criminal records, and the content of private communications.

## 3. Translating into the system

| Principle | Technical form |
|---|---|
| Legal basis and consent | Consent table: who, purpose, text version, time, time withdrawn. Marketing is separate from terms of service. Withdrawing is as easy as giving |
| Minimization | Every column has a reason. Store the verification result, not a copy of the identity document, when that is enough |
| Purpose limitation | New uses, including training AI models, need a new basis |
| Access, correction, deletion, portability | Export and deletion flows that reach files, caches, search indexes, analytics, third parties, and a rule for backups |
| Storage limitation | Retention period per data type and an automatic deletion job. Data that must be kept is separated |
| Security | Encryption, least privilege, access trail, masking on screen and in logs |
| Accountability | Processing records, and an impact assessment for high-risk processing |
| Third parties and cross-border transfers | List of processors, agreements, server regions, transfer basis |
| Incidents | Logs sufficient to answer whose data, what, and when. Reporting deadlines per region and templates prepared in advance |
| Automated decisions | An explanation and a human review path when the impact is significant |

## 4. Often missed

- Personal data in URLs, logs, error trackers, session recordings, and file names.
- Production data used in staging. Use synthetic data or data that has been irreversibly masked.
- Treating a hashed email or phone number as anonymous; both can still be guessed back.
- Account deletion that only sets `deleted_at` and never removes the content.
- Analytics scripts running before consent in regions that require it.
- An export of one person's data that also contains someone else's.

## 5. Verify

Create a test account, use every feature, request an export, then delete it. Search for its email in the database, file storage, indexes, queues, and logs. Whatever remains must have a written reason.
