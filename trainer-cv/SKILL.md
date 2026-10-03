---
name: trainer-cv
description: Build or update a CV for an IT trainer or technical instructor through a guided interview, and export it as a structured, bilingual-ready YAML data file that a static site (Jekyll) and PDF templates can render. Use this skill whenever the user wants to create, update, restructure or export a training or teaching CV, a trainer profile, a course catalogue for a CV, or a CV data file in YAML, and also when they mention trainer.yml, a CV for giving courses, or turning LinkedIn or an old CV into a trainer CV, even if they don't say "skill" or "YAML".
license: CC-BY-SA-4.0
version: "0.1.0"
metadata:
  author: "Alfonso Alba <alfonso@alfonsoalba.com>"
  type: workflow
---

# Trainer CV

Help a person who teaches technical courses produce a CV that sells their training work, then export it as a YAML data file. The YAML is the single source for every output (web page, PDFs in several languages, public and private versions), so the person can edit it by hand later without regenerating anything.

A trainer CV differs from an engineer CV: the course catalogue and the teaching record lead, and the engineering career is supporting evidence that the person teaches what they have done in production.

## Workflow

### 1. Find the starting point

Ask what already exists and read it before asking anything else: an existing `trainer.yml`, project notes from an earlier session, an old CV, a LinkedIn profile, a personal site, public course material.

- If a `trainer.yml` already exists, this is an update. Read it, keep its structure, and change only what the person asks for.
- LinkedIn, YouTube, Coursera and similar sites usually block automated reading. When a fetch fails, say so and ask the person to paste the content. Never fill the gap from memory.
- Look at public course material when there is any. Its scope, the labs and the dates tell you what the course really covers and whether it needs a refresh.

### 2. Report gaps and propose sections

Tell the person what you found, what is out of date, and what a trainer CV needs that is missing. Then propose the sections. The default set, in order:

1. Header: name, headline, location and travel availability, contact, links
2. Profile: three or four sentences
3. Training in numbers
4. Courses I teach: the catalogue
5. How I teach
6. Training experience
7. Engineering experience, condensed
8. Talks and community
9. Education and certifications
10. Languages, including the languages courses are delivered in

### 3. Interview, one topic at a time

Work through the gaps as a conversation. Ask one question per message, apply the answer, show the changed text, and move on. People answer faster and more accurately this way than when handed a questionnaire.

- Many people dictate their answers. Names and numbers arrive garbled ("Cloud" for Claude, "13" for 30). Repeat back any name or figure you had to interpret, and confirm it before it enters the CV.
- For every course in the catalogue collect: name, audience and level, usual duration, and whether it has actually been delivered, when, and roughly how often.
- For the delivery format collect once for the whole catalogue: in person or remote, platforms used, schedule flexibility, maximum group size, languages.
- For the teaching record collect, per period: topics, sectors, rough counts, and whether the work was direct or through training providers.
- When you make an editorial choice (leaving something out, renaming a course, softening a claim), say what you did and why in one or two lines, so the person can overrule it.

### 4. Apply the content rules

These rules exist because a trainer CV is read by training companies that will check the claims, and because client relationships are often confidential.

- **Only verified numbers.** Use figures the person can back with records, stated as floors ("110+"). If a figure is unknown, leave it out and note it as an open item. Never estimate on the person's behalf.
- **Honest course status.** Label every course: `established` (taught many times), `delivered` (taught, with years), `returning` (taught in the past, back in the catalogue) or `new` (never delivered). Technologies the person could teach but has not go on an "available on request" line. A visible "new" label answers the question a client will ask anyway.
- **Public and private clients.** Ask which clients may be named publicly. Everyone else appears in the public data as a sector ("automotive industry", "banking"). Named clients without permission belong in a separate private file that never enters a public repository. Courses delivered through a provider may need the provider's consent even for a private document; say so, and note that you are not a lawyer.
- **Never-disclose clients.** If the person says a client cannot be disclosed in any way, keep it out of every file, by name and by description. Fold it into a broader sector that the person also worked in. Add the name to the forbidden-terms list for the validator.
- **No criticism of former colleagues or employers.** Rewrite difficulties as what the person achieved.
- **Soft skills as behaviours.** Write a "How I teach" section describing what the person does in a classroom. Lists of adjectives ("patient, good communicator") are skipped by readers.
- **Engineering experience is secondary.** One line per older role and at most four bullets for the most recent one, chosen for what they prove about the courses. Keep the detail you cut in the notes for a future engineer CV.
- **Cut weak material.** Vanity metrics, closed side projects and off-profile courses (for example end-user courses in a catalogue for engineers) dilute the CV. They can still count toward totals.
- **Evidence beats claims.** Link public course material, recorded talks and verifiable certificates wherever they exist.

### 5. Export the YAML

The structure of the data file is defined by a JSON Schema, `assets/trainer.schema.json`. JSON Schema validates YAML as well as JSON, because both parse to the same data. Read the schema before writing: it lists every field, which ones are required, the allowed values, and a description of what each field is for. Start from `assets/trainer-template.yml` for a new CV.

The conventions the schema enforces, and why:

- Translatable text is a map keyed by language code (`en`, `es`). Fill the languages the person has approved and leave the others out, so missing translations are easy to find.
- Text fields may contain inline Markdown for bold, italic and links. Quote any value that starts with `*`.
- Dates are quoted strings, `"YYYY"` or `"YYYY-MM"`, and `end: null` means present. Quoting stops YAML parsers from converting them, so templates control the display format per language.
- Structure lives in fields (hours, status, sectors, clients) and stays out of prose, so templates can render the same data as a table on the web and a list in a PDF.
- Unknown keys are rejected, which catches typos. If the person needs a new field, add it to the schema first.

Deliver the schema next to the data file and keep this comment as the first line of the YAML, so editors with the YAML language server (VS Code, Neovim and others) give autocompletion and inline errors:

```yaml
# yaml-language-server: $schema=./trainer.schema.json
```

Then validate:

```bash
pip install pyyaml jsonschema
python scripts/validate_cv.py trainer.yml
python scripts/validate_cv.py trainer.yml --forbid forbidden.txt   # one never-disclose term per line
```

The script checks the file against the schema and adds what a schema cannot express: warnings for missing translations, empty text and leftover TODO markers, and errors for forbidden terms. Fix every error. Report warnings to the person as open items.

Public data only goes in this file. Named clients without permission go in a separate, git-ignored file keyed by the same `training_experience` ids, which templates merge only when building private outputs:

```yaml
# trainer_private.yml
training_experience:
  cursos-de-git:
    clients: [Client A, Client B]
```

### 6. Deliver

Give the person the YAML file, the schema, and a short list of open items: unverified figures, missing syllabus links, material that needs refreshing, translations to write, and profiles elsewhere (LinkedIn, their own site) that now contradict the CV. If the session was long, offer a notes file recording decisions and verified facts so a later session can continue. Keep never-disclose names and private client names out of those notes.

Rendering the page and the PDFs is outside this skill. The data file is designed for Jekyll (`_data/cv/trainer.yml`, read as `site.data.cv.trainer`) with separate web and print layouts.
