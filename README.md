# household-name-lock

People filling a form that has to name the whole household.

Every name is in the draft or in the gaps. This does not give tax or aid advice.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/household-name-lock
```

Manual:

```bash
cp -r skills/household-name-lock ~/.claude/skills/household-name-lock
```

## Command

```bash
python skills/household-name-lock/scripts/check.py check skills/household-name-lock/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
