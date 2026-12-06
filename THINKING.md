# Thinking — The One-Sentence Office Joke-Off

## The brief
One original office-life joke, exactly one sentence, 1–199 characters.
Judged head-to-head by an AI comedy editor, in order: (1) plainly office-life,
(2) genuine laugh with a surprising turn, (3) original premise/phrasing,
(4) clear on one read, (5) every word pulls toward the laugh — shorter/sharper wins.

## Candidates

### A. The plant poster (CHOSEN)
> HR replaced our dead office plant with a laminated poster of a plant and a calendar invite titled 'Watering the Poster.'

- Setup: dead office plant, HR "fixes" it. Turn: the fix is a poster *plus* a calendar
  invite to water the poster — bureaucracy applied to a fake plant. Two beats of
  absurdity in one sentence, and the second (the invite) reframes the first.
- Plainly office: HR, calendar invite, office plant. Original: nobody's stock joke
  is about watering a poster. Clear on one read. ~120 chars, no padding.

### B. Reply-all
> I replied-all 'Sounds good!' to the whole company and now my inbox has 400 replies, one resignation, and a stranger asking who I am.

- Good escalation (400 replies → resignation → "who are you"), but the reply-all
  disaster is a well-worn premise and the punchline lands on confusion rather than
  a surprising turn. Longer (~140 chars) with three beats that dilute each other.

### C. Performance review
> My review says I 'exceed expectations at attending meetings about the work I never get to do.'

- Sharp and true, and the quoted-phrase framing is clean. But it is essentially a
  complaint with a twist, not a joke with a surprising turn — the payoff is
  predictable once you read "meetings about the work". Also leans on the
  meetings cliché without reframing it.

### D. The printer
> The printer finally worked, so IT hauled it away for maintenance and left a form to request a printer.

- Decent reversal (working printer gets removed), but "printer" is explicitly a
  stock office cliché and the twist, while ironic, is a single beat that a reader
  can see coming from "so IT hauled it away".

## Why A beats the others
A is the only candidate with a genuine double turn: poster-as-plant is absurd,
and then the calendar invite to water it escalates the absurdity in a way the
reader cannot predict from the setup. B and D recycle familiar premises
(reply-all chaos, broken printer); C is a witty complaint, not a laugh. A is
also the tightest: every word is either setup (dead plant, HR) or payoff
(laminated poster, invite titled 'Watering the Poster.').

## Entry
`HR replaced our dead office plant with a laminated poster of a plant and a calendar invite titled 'Watering the Poster.'`

- Length: 120 characters (gate: 1–199), one sentence, one line.
- Verification: `python3 main.py` run twice with different
  `MAKEFUN_OUTPUT_DIR` values produces byte-identical `entry.txt`
  (sha256 recorded in README); `validate()` in main.py enforces the gate
  (1–199 chars, single line, single sentence) before writing.
