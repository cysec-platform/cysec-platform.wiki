# JAXB

The platform's domain types — questionnaires, questions, options, answers, attachments, library references — are not hand-written Java classes. They are **generated at build time** from a single XSD using JAXB. This page explains where the schema lives, how the generation is wired, what is customised, and why the build is structured this way.

# Overview

There is exactly one XSD in the platform: `questionnaire.xsd`. It lives in the **bridge module** (`cysec-platform-bridge`), and the bridge's Maven build runs JAXB against it to produce a tree of Java DTO classes. Both `cysec-platform-core` and every coach implementation depend on the bridge, so all three sides share the *same* generated types — no parallel hand-maintained models, no JSON-vs-XML drift.

# The schema

The XSD sits at `cysec-platform-bridge/src/main/resources/questionnaire.xsd`. The schema's target namespace is `https://smesec.eu` and its root element is `<questionnaire>`, defining the full coach structure: questions and their options, metadata blocks, attachments, the optional `<library>` reference, and the nested questionnaire fields needed for subcoaches. See [Coaches](coaches) for what these types are used for at the conceptual level.

# How generation is wired up

The bridge's `pom.xml` registers `maven-jaxb2-plugin` (version 0.15.3) with the `generate` goal bound to the `generate-sources` phase. Generated classes land in `target/generated-sources/` under the Java package `eu.smesec.cysec.platform.bridge.generated`.

Because the plugin is bound to `generate-sources`, generation runs automatically as part of any `mvn compile`, `mvn install`, or `mvn package` invocation. No separate command is required — modifying the XSD and rebuilding is enough.

# Customisations

Next to the XSD there is one binding file, `XMLBinding.xjc`. It applies two notable customisations:

- **`xs:base64Binary` → `java.lang.String`**, via a custom `Base64Adapter` under `bridge/src/main/java/eu/smesec/cysec/platform/bridge/bindings/`. This is what allows the flatified-coach packaging pattern — binary JARs and assets embedded as base64 inside the coach XML — to surface in Java as plain `String` properties rather than `byte[]`. The adapter encodes / decodes on the fly during marshalling and unmarshalling.
- **`choiceContentProperty="true"`** globally, which affects how XSD `<xs:choice>` groups map to Java properties (collapsing them into a single content property instead of one property per branch).

# Why the bridge owns this

The bridge module exists in its current shape specifically to be the *shared contract* between the platform and the coaches it runs. The architectural rule is that coaches depend only on the bridge — never on `cysec-platform-core`. By performing JAXB generation inside the bridge, both consumers compile against the same DTO classes without introducing a circular dependency. The XSD is, effectively, the contract: any data the platform persists or hands to a coach goes through types that originate in `questionnaire.xsd`.

# Modifying the XSD

Editing the XSD is a **breaking-surface change**. The bridge is published as a versioned artifact, and every coach has to be rebuilt against the new bridge version before a platform built against the same version can load it.

- **Additive changes** (new optional elements or attributes, new question types) are generally safe — older coaches keep working.
- **Removals, renames, and tightened cardinalities** will break older coaches at JAXB-unmarshal time. They require coordinated rebuilds and a bridge version bump.

When in doubt, prefer adding rather than restructuring.

# Related

- [Coach interface](coach-interface) — how the generated DTOs are used at runtime, including the JAXB unmarshal that happens when a coach is loaded into the cache.
- [Coaches](coaches) — the conceptual picture of what a coach is and why the bridge sits between platform and coach.
- [Metadata](metadata) — what the `<metadata>` blocks defined in this schema actually carry at runtime.
