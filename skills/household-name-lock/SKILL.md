---
name: household-name-lock
description: "Checks a household list so every person you named is in the draft or marked as a gap. Use when preparing a FAFSA household list, a lease occupant list, or a school emergency form."
license: MIT
---

# Household names

Every name is in the draft or in the gaps. This does not give tax or aid advice.

This is for People filling a form that has to name the whole household. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste every name that must be accounted for, then the draft.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "names": [
    "Ada Lopez",
    "Ben Lopez",
    "Cam Lopez"
  ],
  "records": "Household 2025 includes Ada Lopez, Ben Lopez, and Cam Lopez.",
  "draft": "The 2025 household is Ada Lopez, Ben Lopez, and Cam Lopez.",
  "gaps": []
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the draft. Every listed name is in the draft or named in the gaps.

Ask: Ship it, or change it?
