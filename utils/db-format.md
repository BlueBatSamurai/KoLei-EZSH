# Dateiformat: BB-TXT-DB

= Ver: 1.0.0 =

_created Sat, 26.12.2026 (@ GitHub Android))_  
_(based on 03.11.)_

**Description:**  
Simple, text-file-based database format for storing large amounts of data, e.g. letter occurences.

---

**Structure:**

Notes:
- Linebreaks or any other whitespace are ignored by the decoder.
- Every file stores *one* table of data, so for an equivalent to a SQL db, one would need multiple files (or an extension of this format...)

1. `[*bb-txt-db]` -> format identifier sequence
2. `[meta] ... [/meta]` -> "meta" section, containing some meta attributes with the following syntax: `<attr>=<value>;` (The order of these attributes is completely irrelevant.)
   - `title` -> The title or subject of this file, or in other words, the name of the contained table.
   - `timestamp` -> Also quite obvious... Maybe could also be stored as a "technical" timestamp number, but an ISO format string like this is more human-readable.
   - `format` -> stores the format version in which this file was created.
   - `rows` -> Probably the most important of these attributes: This value defines the encoding scheme for the `[data]` section. (Column name

---

**Example:**

```
[*bb-txt-db]

[meta]
title=KoLei-WordGen;
timestamp=2026-11-03_09:42:08;
format=1.1.0;
rows=letter_1{str}|>|letter_2{str}|:|count{int};
[/meta]

[about]
n=1;
source=API-Wikipedia;
parsed_chars_total=58903;
filtered_chars=.,+(&%)\;_;
errors=;
duration=00:04:17.3040;
...
[/about]

[data]
e>r:12;
f>q:3;
o>p:4;
a>c:6;
_>s:16;
...
[/data]
```