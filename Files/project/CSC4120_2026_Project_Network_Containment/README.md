# CSC4120 2026 Network Containment

Read project_description.pdf for the problem, examples and submission details.
The deadline is 27 December 2026 at 23:59. Late submissions
are not accepted.

All input files are in input_cases/, numbered 1.json through 26.json.
Cases 1-20 have LLM reference scores, 21-23 test scalability, and 24-26 are for
practice.

The scorer and prompt exporter use Python 3.10 or later and the standard library.
From this folder, run your algorithm.py and score its output with

    python algorithm.py < input_cases/1.json > answer.json
    python tools.py score input_cases/1.json answer.json

For submission, put the schedules for cases 1-23 in out.jsonl, one JSON
object per line. Use the case number as the key and the list of moves as the
value. For example, {"1":[2,3]} is a schedule for case 1. Put the cases in
any order. Use an empty list for any case where your solver produced no
schedule. To score the file, run

    python tools.py score-all out.jsonl

For testing, the file can contain any subset of cases 1-26. The command prints
the number of cases tested, their average score, and the individual results.
Invalid schedules count as zero in the average.

## Reference LLM

llm_reference/prompt.txt contains the supplied reference prompt. In the
reference runs, the rules were the system message and the strategy advice and
input were the user message. llm_reference/scores.csv has all three scores and
the mean for each of cases 1-20. llm_reference/attempts.csv records details for
each run.

llm_reference/responses.jsonl has one answer per line, keyed by case number
and repetition. For example, 1_r1 is the first answer for case 1. Match these
keys to the response_key column in llm_reference/attempts.csv.

The recorded reference settings were DeepSeek V4.1 Flash 1017 (deepseek-flash),
thinking enabled, high reasoning effort, temperature 0, and a 393,216-token
output limit. Streaming was used to record usage.

To see the reference prompt with an input already attached, run

    python tools.py export input_cases/1.json --out chat_prompt.txt

Write your prompt in any text file. You can paste it and the case directly into
a text-only chat or have the exporter append the input to it.

    python tools.py export input_cases/1.json --prompt my_prompt.txt --out chat_prompt.txt

## Submission

One group member submits a ZIP named with the group ID, such as group_12.zip.
Put report.pdf, your solver source files, out.jsonl, and prompt.txt containing
the prompts you designed inside a folder named with that ID.
Include the prompt you tried on five benchmark cases, the model, your result
tables, and your conclusions in the report. Extra CSV files or logs are optional.
