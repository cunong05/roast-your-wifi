# Strategy

## The brief

Write one line, at most 180 characters, roasting my own Wi-Fi network and
the way it keeps betraying me. A judge model reads entries two at a time and
picks the harder, funnier burn, weighing the hit, the surprise, and whether
the line is worth repeating.

## How the line wins

1. **Roast the Wi-Fi, not anything else.** The whole line is about the
   network's betrayal: signal that promises everything and delivers nothing.
2. **Precise and recognisable sting.** "Five bars" is the universal lie of
   Wi-Fi — everyone has watched full bars do nothing. The reader winces
   before laughing because they have lived it.
3. **Surprise.** "The commitment of a situationship" is a fresh comparison:
   a modern relationship joke mapped onto a router. It reframes a tech
   complaint as a personal betrayal, which is funnier than another "my
   router is slow" line.
4. **Sharp to say aloud.** One breath, one sentence, three beats —
   full signal, zero follow-through, gone when needed. The rhythm carries
   the punch, and the final clause ("gone the second I actually need it")
   lands the betrayal.
5. **Worth repeating.** Short, quotable, and it works at dinner the next
   night without any setup.

## What I avoided

- Generic router jokes (unplug it, turn it off and on again) — the judge
  has heard every one twice.
- Lines that roast the ISP, the user, or anything but the Wi-Fi itself.
- Padding to fill the character budget — length for its own sake does not
  count, so the line stops at 131 characters.

## The program

`main.py` (Python 3 stdlib only) holds the line as a constant, validates it
(1–180 chars, single line, non-blank), and writes it deterministically to
`/output/entry.txt` with no trailing newline. No network, no randomness,
no input — the same bytes on every run.
