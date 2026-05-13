# Metadata

Metadata is a generic, key-value extension mechanism baked into the questionnaire schema. The XSD reserves space for `<metadata>` blocks at several points in the model — but it does *not* constrain what these blocks contain. This is the platform's main answer to the question "how do we attach domain data without changing the schema every time?" — scores, badges, recommendations, per-question logic configuration, instance state, and so on are all carried as metadata.

The mechanism is powerful, but the trade-off is that **meaning is established by convention, not by the type system.** Two metadata blocks with the same XML shape can mean entirely different things depending on their namespace string. That is what makes the system both flexible and easy to misread on first encounter.

# Where metadata can sit

The XSD permits `<metadata>` blocks on:

- the questionnaire itself,
- individual `<question>` elements,
- `<block>` elements (groupings of questions),
- the `<answers>` collection and individual `<answer>` records.

In other words, metadata can hang off almost any node in the questionnaire tree. The same key-value shape is reused at every level.

# The XML shape

```xml
<metadata key="example.namespace">
  <mvalue key="title"><stringValue>Hello</stringValue></mvalue>
  <mvalue key="weight"><stringValue>3</stringValue></mvalue>
</metadata>
```

A `<metadata>` block has a single `key` attribute — its **namespace** — and a list of `<mvalue>` children. Each `<mvalue>` has its own key and either a `<stringValue>` or a base64-encoded `<binaryValue>`. The namespace key is typically *dotted* and may carry an embedded identifier (for example `example.namespace.itemId`) so that several instances of the same kind of metadata can coexist on the same parent node. The platform does not enforce that pattern — it is a widely used convention.

# Two roles for metadata

The same XML construct serves two quite different purposes. Distinguishing them is the most important thing to understand about the system.

**As an opaque carrier for coaches.** A coach can put anything it likes into `<metadata>` blocks on its own questionnaire or on individual questions. The platform persists these blocks unchanged and hands them back to the coach at runtime. The platform does not interpret them. A common pattern is for a coach to encode question-visibility rules, scoring logic, or recommendation triggers in metadata, and have its own `CoachLibrary` read them back on each user response to decide what to show or compute. See [Coaches](coaches) for the broader picture and [Coach interface](coach-interface) for how a coach gets at this data at runtime.

**As a shared convention shipped by the bridge.** The bridge module additionally ships a small set of *named* metadata schemas — `Rating`, `Badge`, `Recommendation`, `Resume`, `Skills`, `State`, `LastSelected` — together with namespace constants like `_cysec.rating` and `_cysec.badges`. Both platform code and coach code use the same Java classes (because they live in the bridge) to read and write these namespaces. This is how cross-cutting concerns such as scoring, badges, and recommendations stay consistent across different coaches without becoming first-class elements in the XSD.

# The annotation layer

The bridge defines three annotations that allow these typed wrappers to be marshalled to and from raw `Metadata`/`Mvalue` JAXB objects via reflection:

```java
@MdNamespace("example.namespace")
public class ExampleWrapper {
  @MdId            private String id;
  @MvKey("title")  private String title;
  @MvKey("weight") private int weight;
}
```

`MetadataUtils.toMd()` and `fromMd()` perform the conversion. This conversion path is *optional* — code that does not want type-safe access can read the raw `Metadata` / `Mvalue` tree directly. The annotation pattern simply makes it more pleasant when working with well-known namespaces.

# Why this is confusing-but-powerful

The same XML construct simultaneously serves as an open extension point for individual coaches *and* as a vehicle for platform-wide conventions like scoring. There is no schema-level distinction between the two — **the namespace string is the entire contract.** On top of that, metadata can hang off four different node types, is mutable at runtime, and ends up serialized into per-company XML files alongside the answers.

The upside is genuine, though: most "small additions" to the domain model — a new piece of state, a new kind of recommendation, a new coach-private flag — never require an XSD change, a JAXB regeneration, or a coordinated coach-bridge version bump. The cost of that flexibility is that readers of the data have to know the conventions they are looking at.

# Persistence and access at runtime

Metadata blocks flow through the same persistence path as the rest of the questionnaire state. They live in the cache while a session is active (see [Cache](cache)) and are written out to the per-company XML files under `data/` (see [File System](file-system)). Coaches read and write metadata via the `ILibCal` interface exposed by the bridge — see [Coach interface](coach-interface). The platform-side typed-wrapper helpers (Badge, Rating, Recommendation, …) live under `cysec-platform-bridge/src/main/java/eu/smesec/cysec/platform/bridge/md/`.

# Related

- [Coaches](coaches) — what a coach is and why opaque metadata is useful to it.
- [Coach interface](coach-interface) — the runtime API (`CoachLibrary`, `ILibCal`) coaches use to access metadata.
- [JAXB](jaxb) — how `Metadata` and `Mvalue` come into existence at build time.
- [Cache](cache) — how the questionnaire model, including metadata, is held in memory.
- [File System](file-system) — where metadata ends up on disk.
