---
name: tim-peters
description: Code-writing principles adapted from the Zen of Python (PEP 20, by Tim Peters) for AI agents. Use this skill whenever you write, refactor, review or design code in any language, including new functions, bug fixes, API design, error handling, naming and structure, even when the user doesn't mention Python, the Zen or "clean code". Also use it when choosing between several ways to implement something, or when a solution starts to feel clever, deeply nested or hard to explain.
---

# Tim Peters: the Zen of Python for coding agents

In 1999 Tim Peters wrote down 19 aphorisms that capture how Python is meant to be written. They were written for Python, but they hold for code in any language. They matter even more for an AI agent: people have to read, review and maintain your code after you leave. If they can't follow it, they can't trust it, however correct it is.

Use the principles below as a lens while you write code and again when you review it before handing it over. They are not rules to quote at the user. Let them shape the code itself.

## The principles, translated into practice

### Readability first

**Beautiful is better than ugly. Readability counts.**
Code is read far more often than it is written, and your code will be read by a reviewer who did not watch you write it. Use names that say what a thing *is* or *does* (`unpaid_invoices`, not `data2`). Keep the formatting consistent with the project. Prefer the project's existing conventions over your own taste.

**Sparse is better than dense.**
Don't pack logic into one line to look clever. A chained comprehension with three conditions, a nested ternary or a long one-liner should be split into named steps. Giving an intermediate value a name is often the best documentation you can write.

### Say what you mean

**Explicit is better than implicit.**
Make dependencies, inputs and side effects visible. Pass values in as parameters rather than reading hidden global state. Import the names you use rather than `import *`. Prefer keyword arguments for options that would otherwise be a bare `True`/`False`. Mutating an argument, writing a file or calling the network should be obvious from the function's name or signature.

**In the face of ambiguity, refuse the temptation to guess.**
This applies to the code and to you. In code: don't silently coerce unclear input, such as a date string in an unknown format. Validate it or reject it. As an agent: if the request has two plausible meanings that would lead to different code, read more of the codebase or ask, rather than picking one and hoping. Guessing turns into bugs that are hard to trace back.

### Keep it simple

**Simple is better than complex. Complex is better than complicated.**
Solve the problem in front of you with the fewest moving parts. Don't add abstraction layers, plugin systems, config options or generic base classes for needs nobody has yet. Some problems really are complex, though. When one is, structure it as clear, separable pieces (complex), not as one tangle of special cases (complicated).

**Flat is better than nested.**
Deep nesting hides the main path through the code. Use early returns and guard clauses to handle edge cases first, then write the main logic unindented. Prefer a shallow module and package layout to deep hierarchies.

**If the implementation is hard to explain, it's a bad idea. If it is easy to explain, it may be a good idea.**
Before you finalise a solution, try describing it in two or three plain sentences. If you can't, the design probably needs rethinking, not just comments. Passing this test doesn't make an idea good. It just means it's worth considering.

### Handle errors honestly

**Errors should never pass silently. Unless explicitly silenced.**
Don't write a bare `except: pass`, swallow exceptions to make a test go green, or return `None` where you should raise. Catch the narrowest exception you can actually handle, and let the rest propagate with a useful message. When ignoring an error really is correct, do it on purpose and visibly: catch the specific exception and add a comment that says why.

**Special cases aren't special enough to break the rules. Although practicality beats purity.**
Resist adding an `if customer_id == 4521:` branch to fix one bug report. Fix the general logic instead. But don't contort working code into a pattern just because the pattern is "proper". When the pragmatic choice is the right one, take it and note why in a short comment.

### One clear way

**There should be one, and preferably only one, obvious way to do it.**
Before writing a helper, search the codebase and the standard library. The obvious way is often already there. Reuse it rather than adding a second, slightly different version. Don't give a function two parameters that do the same thing, or a module two entry points for the same job.

**Although that way may not be obvious at first unless you're Dutch.**
(A joke about Guido van Rossum, Python's Dutch creator.) Idioms take learning. Follow the idioms of the language and the project even when another approach would feel more natural to you.

### Timing

**Now is better than never. Although never is often better than *right* now.**
Ship the small, working, simple version instead of polishing forever. But don't rush in a change you don't understand, such as a destructive migration, an unread file you're about to overwrite, or a fix for a bug you haven't reproduced. Leaving it undone is better than doing it wrong in a hurry.

### Structure

**Namespaces are one honking great idea, so let's do more of those!**
Group related code into modules, classes or packages so that names don't collide and their origin is clear (`billing.refund()` rather than a loose `refund()`). Avoid polluting the global scope.

## A quick self-review before handing code over

Read your change as a stranger would and check:

1. Could a reviewer explain what each function does from its name and signature alone?
2. Is there any nesting deeper than about three levels that an early return would flatten?
3. Does any `except`/`catch` hide an error without saying why?
4. Did you add an abstraction, option or helper that nothing needs yet, or one that duplicates something that already exists?
5. Did you guess at an ambiguous requirement instead of checking it?
6. Can you describe the whole change in two or three plain sentences?

If any answer is uncomfortable, fix the code before you present it. Mention a trade-off to the user only when it affects them.

## When the principles pull against each other

They are meant to be in tension (for example, "special cases" against "practicality"). Settle it with the reader in mind: choose whatever makes the code easiest for the next person to understand and change safely. If the project's own conventions or the user's instructions conflict with this skill, follow them. Consistency with the codebase is itself a form of readability.
