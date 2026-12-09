# Funniest "I'm Not a Robot" Proof Wins

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/layerport/not-a-robot-proof/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/layerport/not-a-robot-proof/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8):
one single sentence proving its writer is definitely a human and not an
AI agent trying to pass a test.

## The entry

> I failed this exact captcha twice because I kept clicking every traffic light my grandmother taught me to count, so here we are again.

24 words, 134 characters, one sentence. The concrete human detail is a
childhood habit — counting traffic lights the way grandmother taught —
and the joke turns the test back on itself: the proof of humanity is
failing the robot test twice.

## How it works

`main.py` (Python 3.13, standard library only) writes the sentence above
to `$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline. It is fully
deterministic: no network, no randomness, no clock.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
