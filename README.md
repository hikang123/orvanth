# ORVANTH

**Architecture & Design**

ORVANTH is a security architecture research project about a question that comes up whenever software acts on someone's behalf: does the action still serve the purpose that person approved?

A user might ask an assistant to summarize a document on their computer. Reading the document fits that request. Sending a copy to an external service changes who can see it, even if the assistant already has network access. ORVANTH explores how systems can respect that distinction while allowing the user to continue their work.

The project considers conventional software, AI tools, and connected devices. Its goals include protecting privacy, preserving a person's ability to change their mind, and making the effects of automated actions understandable.

## Development status

Current work focuses on defining the architecture and testing its assumptions through design review. Future work is intended to examine representative scenarios in a prototype and document the limits of what individual platforms can observe or control.

The [technical overview](TECHNICAL_OVERVIEW.md) describes the architectural responsibilities and illustrative use cases.
