---
name: score-reel
description: The promise card (Stop, Stay, Send, band) for every plan, watch-only, logged and never blocking.
---
# score-reel
Fill one card per plan, as "promise" (AGENT.md 5.2). Short, concrete, no hype words; guesses are honest, not hopeful.
"promise": {
  "stop": {"see": "what is on screen in second 1", "why": "why a stranger stops", "skip_pct": 50},
  "stay": {"payoff": "the thing they stay for", "at_s": 12, "hold_pct": 25},
  "send": {"to": "who they send it to", "why": "what the sender gets from sending it", "share_pct": 0.5},
  "face": "the star or actress in second 1, if any",
  "band": "1k-2k",
  "p_clear": 0.4
}
Typical now: 58% skip, 20% hold, 0.2% shares, median about 200 views. A reason to send is built into the content,
never asked for ("send to your plus one" got 0 shares). A weak Stop sinks a strong Send (Se7en). "p_clear" is the chance (0-1) it clears the round's bar (band_bar in promise.yaml). No other text.
