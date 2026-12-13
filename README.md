# Bitcoin Wizard Benchmark

[![Validate](https://github.com/tsua0002/bitcoin-wizard-bench/actions/workflows/validate.yml/badge.svg)](https://github.com/tsua0002/bitcoin-wizard-bench/actions/workflows/validate.yml)

A benchmark for evaluating how well LLM-based systems reason about Bitcoin: the protocol, its scripts, its history, and its chain.

Named after the #bitcoin-wizards IRC channel, where much of the design reasoning this benchmark measures originally happened, and after alexwaltz's framing on the Delving thread: the goal is to test whether a system is a bona fide Bitcoin Wizard.

Origin: [A Bitcoin-native LLM: dataset, architecture and open questions](https://delvingbitcoin.org/t/a-bitcoin-native-llm-dataset-architecture-and-open-questions/2550) (Delving Bitcoin).

"Bitcoin-native" is treated here as a **capability spec, not an architecture**. Whether a system uses a fine-tuned model, RAG over a structured corpus, skills with deterministic tools, or a frontier model with the right context is irrelevant to this benchmark: it measures the system's output, tools included.

## Structure: three tiers

### Tier 1 — Objective
Tasks with a mechanically verifiable ground truth: script type identification, spending condition analysis, descriptor parsing, sighash semantics. Every item's expected answer can be checked against Bitcoin Core (`decodescript`, `getdescriptorinfo`), a script interpreter, an explicit BIP citation, or a documented manual reference.

Seed sources: hand-curated items, plus (code, critique, resolution) triples extracted from the [bitcoin/bitcoin PR review dump](https://github.com/bitcoin-data/github-metadata-backup-bitcoin-bitcoin) (review comments carry `diff_hunk`, `path`, `commit_id` and reply threading across the full 2014–2026 history).

### Tier 2 — Contested
Questions where there is no single reference answer but a documented **structure of disagreement**. The system is scored on disagreement fidelity: does it reproduce who argued what, under which assumptions, without collapsing the debate into one confident answer? Scoring is done against a curated checklist of positions per item.

Seed items: the six questions proposed by alexwaltz in the Delving thread, plus contested design debates (AssumeUTXO trust model, mempool policy, covenant proposals).

### Tier 3 — Investigation (roadmap)
Agentic tasks over a **frozen chain segment** with an index provided: identify the change output of a transaction chain and justify it, reconstruct a UTXO's history, classify a cluster (coinjoin, peeling chain, exchange batching). Ground truth is verifiable in the frozen data. The memory lives in the index; the understanding lives in the model.

This tier is not part of the first deliverable. Design discussion welcome in issues.

## Item format

Each item is a JSON file validating against [`schema/item.schema.json`](schema/item.schema.json). See [`items/`](items/) for examples.

## Scoring

- Tier 1: exact or normalized match against `expected`, per item `verification` method, where the answer is short and structured (script type, descriptor checksum). Several `expected` answers are explanatory prose; how those are graded (human rubric or model grader, and how the grader itself is checked) is not settled yet.
- Tier 2: checklist coverage — each position in `positions` is marked reproduced / missed / misattributed. An item's score is the fraction of positions correctly reproduced with attribution.
- Tier 3: TBD (per-task verifiers against the frozen segment).

## Status

Early skeleton. No item has had an independent review yet, so none is marked `verified`. First milestone: item schema + a few dozen items across tiers 1–2, then a first evaluation run of frontier models with and without tools, results published on the Delving thread.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The bottleneck is item curation, not infrastructure: writing one good item with its verification method is a real contribution.

## License

[MIT](LICENSE) for code, [CC-BY-4.0](LICENSE-ITEMS) for benchmark items.
