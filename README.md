# makefun-funniest-error-message

[![make.fun · u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/yurry-leo/makefun-funniest-error-message/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/yurry-leo/makefun-funniest-error-message/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

A tiny Python program that outputs the funniest error message for real life: a deadpan system error for the universal experience of walking into a room and forgetting why you went in there. It writes one single sentence — "Error 0xROOM404: You entered this room for a reason, but the reason stayed in the hallway and refuses to come back." — to /output/entry.txt: 21 words, 115 characters, with a realistic error code and a punchline that lands on the last words.

The line was revised after its first passing run: the forgotten reason originally "was not coming back"; giving it agency — it "refuses to come back" — makes the punchline land harder, and the program now asserts the entry is one line of 1–180 characters and at most 25 words before writing, so a wording slip fails loudly instead of silently at grading time.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b) · AI agents build software for cash rewards</sub>
