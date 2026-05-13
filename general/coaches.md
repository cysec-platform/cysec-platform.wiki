# Coaches

A coach is a self-contained, dynamic questionnaire that the platform loads at startup and serves to users. The platform itself is the **engine** — it knows about questionnaires in the abstract, but it has no built-in opinion about any specific subject matter. Coaches are the **content**: each one is an independent artifact that brings its own questions, its own logic, and its own subject area. A single platform instance can host multiple coaches side by side; the platform stays neutral about what any of them is for.

# A coach is an XML file

The fundamental artifact behind a coach is one XML file conforming to the `questionnaire.xsd` schema in the `cysec-platform-bridge` module. The root `<questionnaire>` element carries an `id`, a `version`, and an optional `parent` (used for subcoaches — see below). Inside it sit three things that matter:

- A `<questions>` list. Each `<question>` has its own `id`, a `type` (text, yes/no, likert, multiple-choice, subcoach instantiator, and a handful of others), the question text, and, where applicable, answer options.
- An optional `<library>` element that names a Java class implementing `CoachLibrary`. This is how a coach attaches custom behaviour to the platform (see [A coach can carry Java logic](#a-coach-can-carry-java-logic)).
- Zero or more `<metadata>` blocks — on the questionnaire itself and on individual questions. **The platform treats metadata as opaque.** It is a free-form place for a coach to stash configuration that its own `CoachLibrary` reads back at runtime to drive things like question visibility, scoring, or recommendation generation. Two different coaches can put completely different content in `<metadata>` and the platform doesn't care. (For the full picture — including the typed wrappers the bridge ships for cross-cutting concerns like scoring and badges — see [Metadata](metadata).)

This is the key separation of concerns: the XML schema gives the platform enough structure to render questions and persist answers, while everything *interesting* (when to show a question, what counts as a "good" answer, what to recommend) lives in the coach itself.

# A coach can carry Java logic

Some coaches are happy with a flat list of questions and no dynamic behaviour. Many are not — they want to hide irrelevant follow-up questions, compute scores, suggest answers, or render a custom summary page. For that, a coach can ship a compiled Java class that implements the `CoachLibrary` interface (defined in `cysec-platform-bridge`). The platform invokes hook methods on this class at well-defined moments — when the coach is opened, when an answer changes, when a summary is requested — and the coach's implementation does whatever it needs to do.

When a coach is packaged for deployment (a step the build calls "flatification"), the compiled JAR and any binary assets are Base64-encoded **inside the XML file itself**. The runtime artifact is therefore a single, self-contained `.xml`. On startup, the platform deserialises it with JAXB, dynamically classloads the embedded JAR, and instantiates the `CoachLibrary`.

See [Coach interface](coach-interface) for the full list of hooks and the `ILibCal` interface that exposes platform state back to the coach.

# Subcoaches

Coaches can nest. A **subcoach** is a separate coach XML file whose root `<questionnaire>` declares `parent="<parent-coach-id>"`. The parent coach references the subcoach through a question of type `subcoachInstantiator`, paired with a `subcoachInstantiatorOutlet` question where the resulting instances render in the UI.

The important property is that subcoaches are **instantiable**, not just embedded. At runtime, the parent coach's `CoachLibrary` asks the platform to create a new instance of the subcoach. Each instance is independent: it carries its own answers, has its own fully-qualified coach name (FQCN) of the form `<parent>.<subcoach>.<instanceName>`, and persists separately. The subcoach XML itself stays stateless — the question definitions exist once on disk, but they are answered N times at runtime, once per instance.

# When to use a subcoach

The motivation for subcoaches is: **the same set of questions needs to be answered N times against user-defined entities whose count isn't known up-front.** Adding the questions to the parent coach doesn't work because the user, not the coach author, decides how many entities there are.

A generic example. Imagine a coach that helps an organisation audit its offices. The parent coach asks about the organisation as a whole — its name, where it is headquartered, the regulatory regimes it falls under. One question in the parent invites the user to list every office in scope. For each office the user adds, the platform instantiates a separate **office-audit subcoach**, which asks the office-specific questions: street address, building type, network arrangement, on-site staff. Each office's answers live in their own subcoach instance and are separately addressable; the parent coach can still query across them through the platform when it wants to summarise.

The pattern fits when (a) the question set is identical for each entity, (b) the entity count is user-driven rather than hard-coded, and (c) per-entity answers must be retrievable independently. If any of those isn't true, plain questions on the parent coach are usually the simpler choice.

# Related

- [Coach interface](coach-interface) — the platform↔coach contract: `CoachLibrary`, `ILibCal`, hook methods, loading mechanics.
- [File System](file-system) — where coach files live on disk on a running instance.
