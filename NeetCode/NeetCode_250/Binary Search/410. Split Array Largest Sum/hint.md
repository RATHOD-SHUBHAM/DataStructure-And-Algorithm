## Why splitting at the middle index doesn't work

Look at the two examples: the best split is after index 2 in one and after index 2 in the other, but that's a coincidence. In general there's no reason the best cut lies at the middle of the array, and the number of ways to place k - 1 cuts is huge. Also, the cut positions aren't "sorted" in any useful sense, so there's no way to know which half to discard after checking a cut.

So binary search needs a different search space.

## Nudge: look at what the problem asks you to return

Read the last line of the problem again. The output is not a split, it's a number. And bigger or smaller candidates for that number have a predictable effect on whether a valid split exists.

You've already solved a problem with this exact shape: Capacity to Ship Packages (1011). There, you didn't search over how to load the ship. You guessed a capacity and then counted days.

## Your turn

Fill in the right column for this problem, in your own words:

                                                    Shipping (1011)	                            Split Array (410)
What I guess	                                    a ship capacity	                                    ?
What I then count (greedy, left to right)	        number of days needed	                            ?
Condition that makes the guess "feasible"	        days needed <= days	                                ?
Do I want the smallest or largest feasible guess?	smallest	                                ?