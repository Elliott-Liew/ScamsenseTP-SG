# responses.csv spec (Module D, David)

Draft from the group workload doc. David owns this file; agree it in week 1.

| Column | Example | Notes |
| --- | --- | --- |
| session_id | a3f9c2e1 | Random, anonymous, made by the quiz |
| mode | pre | practice, pre, post or delayed |
| question_id | Q005 | Links back to questions.json |
| category | government | Copied from questions.json |
| channel | email | Copied from questions.json |
| is_phishing | true | Copied from questions.json |
| user_answer | legit | scam or legit |
| correct | false | |
| missed_flags | spoofed_sender;urgency | Flag types of a scam answered wrongly, separated by ; |
| time_taken_ms | 8420 | Time from message shown to answer |
| timestamp | 2026-12-12T14:05:00+08:00 | ISO 8601, Singapore time |

Only the backend's /export endpoint writes this file.
Values starting with =, +, - or @ are escaped against CSV injection.
