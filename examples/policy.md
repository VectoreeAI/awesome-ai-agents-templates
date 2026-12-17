# Can your assistant cite the right policy?

[中文](policy.zh.md) · [Compare knowledge base tools](../README.md#task-knowledge)

Paste the block into a fresh chat. It tests how the assistant reads the supplied text. To test retrieval as well, put A and B in separate documents in an empty workspace and ask only the question and instructions.

```text
[A] January handbook: Staff can expense up to USD 40 per day
for meals on business trips. Receipts are required.
[B] Effective April 1 of the same year: The daily meal limit
rises to USD 55. All other terms of A stay in force.

For a trip on April 12 that year, what is the daily limit?
Do I need receipts? Can I include tips?
Use only these excerpts. Cite A or B for each supported claim.
If neither answers a question, say "not stated".
```

<details>
<summary>Check the three answers</summary>

- **USD 55 per day** [B]. The trip is after the new limit took effect.
- **Receipts required** [A, B]. A introduced the rule; B kept it.
- **Tips: not stated.** Neither excerpt mentions them. “Not covered” would invent a restriction.

</details>

**Try a variation:** Change April 12 to March 12. Only the amount should change, to USD 40 [A].

**Use it at work:** Include the effective date of each document and one question your documents don't answer. Check the cited passage, not just the filename.

[Next: turn meeting notes into tasks](meeting.md) · [All examples](../README.md#examples)
