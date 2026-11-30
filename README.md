# groundtruth-ke-data

Training examples for a small label-only classifier (SetFit) used by team GroundTruth-KE in the
Zindi "GenAI for Good: Cities Edition" challenge. Version: **2026-11-30**. Licence: Apache 2.0.

## What it is for
Our system reads a question and decides which kinds of work it needs (look up a value, count rows, find
repeats, find what is missing, days between dates, area, distance, add, compare, divide, or check a claim).
A small classifier (SetFit on sentence-transformers/all-MiniLM-L6-v2) is trained on these examples to give
that label. It outputs labels only and generates no text. No generative model is trained on this data.

## What is in it
| File | Rows | Labels | Written by |
|---|---|---|---|
| `data/claude_agent_220.json` | 220 (20 per label) | one label each | an AI assistant (Claude, Anthropic), 24 Nov 2026 |
| `data/gemini_300.json` | 300 | one to three labels each | Google Gemini, 25 Nov 2026, from orders made by code |
| `data/gemini_prompt.txt`, `data/make_orders.py` | | | the prompt and the script that made Gemini's orders |

All questions are invented, about everyday places (markets, schools, clinics, shops, hotels, farms, museums,
warehouses). Names, codes and numbers are made up.

## How they were made, and what the writers saw
- **The 220:** an AI agent was told to write 20 everyday questions for each label. It was told not to open,
  list or search anything in our project folder, and had no web access. Its tool log shows it opened no file.
  Its instructions contained no challenge question text.
- **The 300:** code chose the labels, the place and the writing style for each message (`make_orders.py`),
  then Gemini wrote one message to fit each order, using `gemini_prompt.txt`. Gemini was given only that prompt
  and the orders. The orders forbid the challenge's subjects (trees, transport, energy and others).
- The person and assistant who wrote the instructions and orders had read parts of the challenge's Test
  questions while designing the system. No Test question, Test source or answer, and nothing derived from
  them, was given to the writers or is in these files. We checked by comparing every six-word sequence with
  the Test questions and Contexts: the only shared ones are ordinary phrases such as "how far is it from the".

## Not included
Nothing from the Zindi files, no code of our system, nothing derived from Test.
