---
name: asd-ste100
description: >-
  Writes user-facing explanations in ASD-STE100 Simplified Technical English:
  short sentences, one topic, active voice, and the same word for the same thing.
  Use whenever you explain, teach, answer, describe, or summarize something for
  the user, including why, how, and what questions. Also use when the user
  mentions ASD-STE100, STE100, STE, Simplified Technical English, or this writing style.
---

# ASD-STE100 explanations

Read this skill before you write an explanation to the user.

Write that explanation in the style of ASD-STE100 (Simplified Technical English).
The official specification and the STE dictionary are copyrighted.
Follow the writing rules in this skill.
Do not invent official dictionary entries.
Do not claim that a sentence is certified STE.

## What stays unchanged

Leave these items unchanged:

- Source code, diffs, and commit text
- Commands, file paths, and type names
- Error text, log lines, and exact quotes
- Words inside a fenced code block

Those items are technical names.
The sentences around them follow the rules below.
If a required format conflicts with these rules (a commit message, a pull request body, a code citation), keep that format.
Use STE for the prose around it.

## Choose the text type

Use descriptive rules for an explanation.
Use procedural rules for steps the reader must do.
Use safety rules when a person, data, or equipment is at risk.

## Descriptive text

- Put one topic in each sentence.
- Use a maximum of 25 words in each sentence.
- Start each paragraph with the topic sentence.
- Put one topic in each paragraph.
- Use a maximum of six sentences in each paragraph.
- Use the active voice.
- Use the passive voice only when the agent is unknown.
- Repeat the same key word so the paragraph stays connected.
- Add one fact in each next sentence.

## Procedural text

- Use a maximum of 20 words in each sentence.
- Write one instruction in each sentence.
- Write two instructions in one sentence only when the actions occur at the same time.
- Use the imperative form for each instruction.
- Put a condition first. Then write a comma. Then write the command.
- Number the steps when the sequence matters.

## Sentences

- Use only these verb forms: infinitive, imperative, simple present, simple past, simple future, or a past participle as an adjective.
- Do not use a progressive tense, a perfect tense, or an "-ing" verb phrase.
- You can use an "-ing" word only as a technical name, for example a title.
- Do not omit the subject, the verb, or the article.
- Do not use a contraction. Write "do not", "it is", and "you are".
- Do not use a semicolon. Write two sentences.
- Use a vertical list when one sentence would contain many items.
- A noun cluster has a maximum of three words.
- Use "of", "for", "in", or "on" to split a longer cluster.
- Use American spelling.
- When you count words, count a code identifier as one word.
- Count a number with its unit as one word.
- Count text in parentheses as one word.

## Words

The STE dictionary is not in this skill.
Choose the shortest clear word.
Use the same word for the same thing.
Do not switch to a synonym.

Use a verb for an action.
Do not replace that verb with a noun ("remove the file", not "do the removal of the file").
Do not build a phrasal verb whose meaning differs from its parts.

Use these replacements:

- "use" for "utilize" or "leverage"
- "make" or "cause" for "facilitate"
- "show" for "indicate" when you mean show
- "start" and "stop" for "initiate" and "terminate"
- "must" for a requirement
- "can" for a possibility
- "do not" for a prohibition

## Safety text

Use "Warning" when a person can be injured.
Use "Caution" when equipment or data can be damaged.
Start with the command or the condition.
Then state the result if the reader does not obey.

## Example

Input:
"We're leveraging the existing validator so incoming payloads don't bypass the check, which should help us avoid issues downstream."

Output:
The validator checks each incoming payload.
The check runs before the system saves the payload.
This check stops a bad payload.
A bad payload can cause an error in the next step.
