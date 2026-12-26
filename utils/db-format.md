# Dateiformat: BB-TXT-DB

Ver: 1.0.0

_created Sat, 26.12.2026 (@ GitHub Android))_  
_(based on 03.11.)_

**Description:**  
Simple, text-file-based database format for storing large amounts of data, e.g. letter occurences.

**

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