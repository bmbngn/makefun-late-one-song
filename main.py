#!/usr/bin/env python3
"""One-line late excuse for make.fun bounty
u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.

Gate (official kit competition.yaml): one UTF-8 text of 1 to 140
characters written to /output/entry.txt. Judge brief, in order:
one short excuse a real person would actually send when running
behind; funny on first read, warm or dry, without meanness or
straining; believable enough that a boss, teacher or friend might
accept it; a voice specific enough to belong to someone; readable
at a glance.

Selection audit (scored against the judge criteria in order;
character counts computed, not estimated):

  WINNER (129 chars): running 15 minutes late, 10 of them spent
  in the car outside finishing a song; confessing beats blaming
  traffic. Angle: the honest confession as the excuse itself.
  This judge rewards believability and a sendable voice above
  surrealism, so the line is built like a real text message —
  status first ("Running 15 minutes late:"), then the admission,
  then the small moral claim that makes it charming instead of
  careless. Almost everyone has finished a song in a parked car;
  almost nobody admits it in the apology. That gap is the joke.

  Arithmetic audit: 10 of the 15 minutes are accounted for by the
  song, leaving 5 unaccounted — exactly the honest residue of a
  real late text, and internally consistent. A song plus its
  replay-the-good-part tail filling 10 minutes in a parked car is
  believable; claiming all 15 would sound invented, claiming 3
  would not explain the lateness. The numbers were chosen so the
  confession is big enough to be the cause and small enough to
  be true.

  Why the rivals lost:
  - Charger, keys, dignity: a clean list joke, but list-of-three
    with a dignity capper is a familiar shape, and it reads as
    written rather than sent.
  - Toddler at the fence: warm and specific, but it needs the
    reader to picture a fence, a neighbour and a toddler before
    the beat lands; the winner is readable at a glance.
  - Ready at 8:40, twenty minutes choosing a shirt owned twice:
    good arithmetic (8:40 + 20 = 9:00) and a real voice, but
    wardrobe indecision is a well-worn shelf and slightly
    self-deprecating where the winner is confessional.
  - Bus came early: funny premise, but it blames the bus, and
    this brief's believability criterion prefers an excuse the
    sender owns.
  - Rehearsed apology: meta and cute, but it is about the
    apology rather than the lateness, and nobody sends it twice.

  Rejected before scoring: traffic, trains, weather, alarm
  failure (overslept shelf), wrong building (used in the sibling
  late-excuse bounty this batch — the four entries must not share
  an angle), and anything with an exclamation mark, which breaks
  the dry text-message register.

Revision notes: the first draft opened "Sorry, I'm 15 minutes
late because..." — "because" promises a justification, but the
line's whole point is that there isn't one, only a confession.
"Running 15 minutes late:" is how the text actually starts, and
the colon lets the admission arrive as the explanation. "Blame
traffic" replaced "lie about traffic": blaming is the stock move
being declined, and it is one word shorter.
"""

LINE = (
    "Running 15 minutes late: I sat in my car outside for 10 of "
    "them finishing a song, and I'd rather confess that than "
    "blame traffic."
)

MAX_CHARS = 140


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"gate: {len(text)} chars"
    assert "\n" not in text, "gate: single line"
    assert text.strip(), "gate: not only whitespace"
    text.encode("utf-8")  # gate: UTF-8 encodable
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
