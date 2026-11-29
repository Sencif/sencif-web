# Interview guide

Use only questions that resolve actual gaps. Adapt their language to the project and use known answers. Do not ask about all examples or all sections in a single turn.

## 1. Intent

Clarify the desired change, its reason and the people or systems benefiting.

- “What do you want to be possible when this intention is complete, and who will use it?”
- “What problem does it solve or need does it address?”
- If scope is ambiguous: “What part do you want to resolve now, and what is deferred?”

If the user has already described the objective, draft an initial version in their words and ask only about boundaries that change the result. Relate it to existing global requirements using the verified relative links to their explicit anchors, as specified in SKILL.md, without assuming full coverage.

## 2. Domain Context

Identify specific terms and rules affecting the result. First read concepts from the global definition.

- “When you say ‘loan,’ when does it begin and end in this project?”
- “Who is involved, and what conditions must they meet to perform that action?”
- “What business rules or exceptions govern this behavior?”

Include relationships, states or events only if relevant. Do not impose a class model or storage structure.

## 3. Success Criteria

Convert expectations into verifiable outcomes, separating situations with different consequences.

- “What must happen for you to consider the objective achieved?”
- “What should happen if that condition is not met?”
- For an imprecise qualifier: “What observable result or measurement could we use to check it?”

Example of precision: turn “an item can be reserved” into “a person can reserve an available item and receives confirmation with the agreed dates,” only if availability, confirmation and dates are already decided. Ask about missing details instead of adding those conditions.

Do not require numerical values for outcomes that can be checked otherwise. Do not turn an interviewer preference into a mandatory threshold.

## 4. Validation

Link each criterion to a feasible check, using the expected result as a reference.

- “What workflow or check would let you confirm it is met?”
- “Is reviewing the result sufficient, or do we need to test different situations?”
- When appropriate: “What data, environment or measurement should be used to check it?”

Use the global testing strategy if available; ask about specifics. You can write “check criteria 1 through 3 with…” without introducing new identifiers or a detailed test plan. Distinguish what must be checked from evidence already obtained: this skill describes future validation.

## 5. Constraints

Clarify delivery boundaries, dependencies and technical decisions that are already mandatory.

- “Is there anything that must explicitly remain outside this intention?”
- “Besides the project's general rules, is there any specific condition we must respect?”
- Only if it affects the result: “Must it work with a real integration or with a simulation at this stage?”

Avoid asking about technologies already established or choosing an architecture by habit. If two decisions conflict, describe the conflict and ask for resolution before incorporating them as compatible.

## 6. Ethical Considerations

Evaluate consequences based on described behavior and known context.

- If data is handled: “What personal data is used and who should be able to see it?”
- If third parties are affected: “What effect could this action have on other people and what boundary should we record?”
- If context does not permit deciding: “Are there any particular considerations about people or their data that we should add to the project's general rules?”

Do not ask for real sensitive information to draft examples or tests. If there are no particular considerations justified by scope, state that briefly without adding generic commitments.

## Resumption and closure

- If the user answers several sections at once, distribute the information and ask only about what remains pending.
- If the user says “we'll decide that later,” retain `[Pending definition: ...]` in its section and continue with independent work.
- If the user asks to modify an intention, briefly explain its current content and focus on the authorized change; do not repeat the interview about preserved decisions.
- If the user asks to save and stop, deliver the draft with its pending items. If already complete, deliver the document without asking for routine second approval or starting planning.
