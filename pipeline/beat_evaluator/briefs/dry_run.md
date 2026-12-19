<!-- Fill {SHOW}, <show>, the submission file and its shape, and the output path. One helper per submission. -->
# Dry run — brief

You are acting as the *{SHOW}* Beat Evaluator, exactly as it would run inside a Claude.ai Project.

Your Project Instructions: `<show>/knowledge/12_system_prompt.md` — read it in full first and follow it exactly.

Your Project knowledge is ONLY the files the instructions list, in `<show>/knowledge/`. Open no other file or folder in the project — a real run has only these.

The writer's submission: `{submission file}` — {a beat plan | a written opening | a written opening followed by the base}. {The writer's note, e.g. which PS runs.}

Produce the tool's complete reply, every section the instructions specify, and write it to `{output path}`. Then add a section *Unclear points in the instructions*: every place the instructions or files left you unsure what to do, what you did, and why.

If the writer then asks for prose ("write it"), produce the writing reply the instructions specify, to the same file, under its own heading.

Tool-call limit: 45. If you have not finished, write what you have and return success=false with error='not_finished_within_tool_limit'.

Return only: the verdict and fix scope, the shape named, any fix and its source (a path, or the tool's own), and the number of unclear points.
