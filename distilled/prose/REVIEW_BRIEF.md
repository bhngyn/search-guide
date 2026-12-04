# Review brief: check prose rewrites for changed meaning (2026-12-04)

Another agent rewrote parts of a field guide for open-source investigators to make them clearer. Each rewrite was meant to keep every fact, hedge and limit, and to add nothing except short explanations that follow directly from the text. A script has already checked that numbers, names, quoted phrases, links and code survived. Your job is what the script cannot see.

Work in /Users/brian/Documents/search-guide. Your input file holds pairs: `=== PAIR <id> | <title or field>`, then `OLD:` and `NEW:`. Be default-skeptical, but do not flag mere style preferences.

Flag a pair only if the NEW text:
1. **Changes the meaning**: a claim becomes stronger or weaker, a condition or limit is dropped ("in one case" becomes general, "may" becomes "will", "some" becomes "all"), who did what changes, or the order of events changes.
2. **Adds a claim** that is not in OLD and does not follow directly from it, including a wrong or doubtful explanation of a term (for example a definition that is technically wrong).
3. **Drops a fact** (an example, a name, a qualifier, a step) without good reason.
4. **Reads worse**: it is harder to follow, awkward, repetitive or meta ("This item has two rules"), or it uses mannered phrasing.

Write nothing else to files. Return, as your final reply, ONLY a list of problems in this form (an empty list is fine):

```
- PAIR: <id>
  ISSUE: <meaning | added claim | dropped fact | reads worse>
  DETAIL: <one or two sentences: what changed>
  FIX: <the exact replacement sentence(s) for NEW, or "use OLD sentence: ...">
```

End with one line: `CHECKED: <n> pairs, PROBLEMS: <n>`.
