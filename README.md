# ORVANTH

[Contribute in English](CONTRIBUTING.md) · [Open an issue](https://github.com/hikang123/orvanth/issues/new) · [Browse pull requests](https://github.com/hikang123/orvanth/pulls)

**Would you let an assistant send a private document to a cloud model after approving a local summary?**

```mermaid
flowchart LR
  A[Proposed action] --> B{Approval active?}
  B -->|No| C[Pause]
  B -->|Yes| D{Same purpose, effect, destination and resource?}
  D -->|Yes| E[In scope]
  D -->|No or unknown| F[Ask again]
```

## Run six consent scenarios

```sh
python3 scenarios.py
python3 scenarios.py --json
```

The [executable examples](scenarios.py) compare synthetic action descriptions with a fixed approval. A local read stays in scope. A cloud upload changes both the effect and destination. Withdrawing consent takes precedence over a matching request.

This teaching model trusts its inputs and compares exact labels. It cannot observe or block real actions. The full architecture remains a research proposal.

[Suggest a counterexample](https://github.com/hikang123/orvanth/issues/new) using a fictional approval, proposed action and expected decision. Please omit private data.

**Architecture & Design**

ORVANTH is a security architecture research project about a question that comes up whenever software acts on someone's behalf: does the action still serve the purpose that person approved?

A user might ask an assistant to summarize a document on their computer. Reading the document fits that request. Sending a copy to an external service changes who can see it, even if the assistant already has network access. ORVANTH explores how systems can respect that distinction while allowing the user to continue their work.

The project considers conventional software, AI tools, and connected devices. Its goals include protecting privacy, preserving a person's ability to change their mind, and making the effects of automated actions understandable.

## Development status

Current work focuses on defining the architecture and testing its assumptions through design review. Future work is intended to examine representative scenarios in a prototype and document the limits of what individual platforms can observe or control.

The [technical overview](TECHNICAL_OVERVIEW.md) describes the architectural responsibilities and illustrative use cases.
