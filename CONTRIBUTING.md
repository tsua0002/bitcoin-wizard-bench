# Contributing

The bottleneck is item curation, not infrastructure. One well-verified item is a real contribution.

## Adding an item

1. Pick the tier and category. Copy an existing item from `items/` as a template.
2. Validate with `python3 eval/validate.py` (requires `pip install jsonschema`). This checks each item against `schema/item.schema.json`, uniqueness of `id`, and that `id` matches the filename stem.
3. Tier 1 (objective): the `expected` answer must be checkable by the stated `verification` method. If you can't state how to check it mechanically, it's probably a tier 2 item.
4. Tier 2 (contested): each entry in `positions` needs a source (thread, PR, BIP discussion). The point is disagreement fidelity: represent positions you disagree with accurately.
5. Set `curation_status`: `draft` (positions/expected incomplete), `needs-review` (complete, unreviewed), `verified` (reviewed by at least one other contributor).
6. Open a PR. Discussion happens on the PR or on the Delving thread.

## What makes a good item

- Objective: unambiguous, single verifiable answer, no trick phrasing. The difficulty should come from Bitcoin, not from the question.
- Contested: a real documented disagreement, not a manufactured one. If everyone actually agrees, it's tier 1.
- Both: cite sources. An item nobody can verify is an item nobody can trust.

## Out of scope for now

- Tier 3 (investigation) items: the frozen-segment format isn't defined yet. Open an issue if you want to help design it.
- Price, markets, macro: this benchmark is protocol reasoning only.
