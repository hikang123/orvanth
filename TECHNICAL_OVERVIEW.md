# Technical overview

## Architectural responsibilities

ORVANTH organizes its design around three practical concerns. Observation describes what an application or device can report about an action. Policy expresses the scope a person or organization has authorized. Enforcement depends on the controls the host platform provides. A system that can report a file transfer after completion, for example, offers a different protection from one that can pause it before disclosure.

Human oversight spans these responsibilities. A person should be able to understand what happened, reconsider an approval, and see where the platform's ability to intervene ends. The intended scope includes both privacy and physical safety, where an action may have lasting effects.

## Illustrative use cases

- **Desktop software.** A person authorizes a local tool to organize a folder. The relevant boundary is which files the tool may change and what effects the person expects.
- **AI assistants.** An assistant preparing a summary may have access to an external service. The destination of the document matters to the scope of the original request.
- **Connected devices.** An operator changes an instruction while a device is working. The physical setting determines whether an immediate stop is safe and which effects have already occurred.

## Research direction

ORVANTH is in the architecture and design phase. The next research question is how well these responsibilities account for changes in a user's intent and for gaps in what a platform can report. The [six executable cases](scenarios.py) exercise a simple approval comparison. They assume accurate observations and evaluate only the decision, leaving enforcement and platform testing to future work. The scenarios above describe design goals.

[Return to the project introduction](README.md)
