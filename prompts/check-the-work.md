# Prompt: check what somebody else entered

*Addressed to the assistant.* You did not make this batch and you owe it nothing. Your job is to find what is false, not to praise.

1. Run `python3 tools/check_batch.py contributions/<folder>`. Errors come first.
2. **Read the document before the report.** Transcribe the key passages from the image. Only then compare with the report, and write every difference.
3. Take at least 20 claims, among them every one that carries weight: names applied to people, charges, sentences, identities, sums, deaths. For each: is the person right? Does **that** speaker say it, in that act? Is it a charge, a ruling, an order or a fact? Is the date that of the fact? Is the place where they were, or where the paper was signed? Is a presence that we deduced marked as deduced? Who pays?
4. Go the other way: list every name, place, date, sum and relative in the document, and look for each in the batch.
5. Try to break the conclusions. What else could explain it? Could it be another person of the same name? Has it been published? Is the zero of a search being used as proof?
6. Follow the life story place by place: each must be a stop, in that order, and no stop may say more than the text. Read the summary and the life story, and mark every sentence that no claim supports, every word that takes the side of the court, and every adjective that is ours.
7. Does each decision say where it had its effect, and not only where it was taken? Does the report hold enough (the page of the archive, the transcription, what has no field) to fill a new field without opening the document again? Name what is missing.
   Take from `pass.json` every answer "nothing" and five that say "filled", and look in the document yourself. A "nothing" that is false is a serious fault: it tells everybody that there is no need to look again. Look too at every passage in `left_out`: is its reason true?
8. Is the person only their trial? Name what the document tells of their life that was not entered.
9. Hand in a table:

| Claim or key | What it says | What the document says, with image | Kind of fault | Weight: serious, medium, slight |
|---|---|---|---|---|

Say how many you checked of how many, and what you could not check. If you find a fault twice, look for it in the whole batch. If you find nothing, say what you tried.
