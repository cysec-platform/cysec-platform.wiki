# Frontend

The CySec platform is a traditional server-rendered Java web application with sprinkles of client-side interactivity — no SPA, no build step, no bundler. The pattern is intentional: keep templating in JSP next to the data, and use JavaScript only to swap server-rendered HTML fragments into the page when the user interacts.

# Architecture

The frontend is split into two cooperating halves:

- **JSP shells** under `cysec-platform-core/src/main/webapp/` are entry-point pages served directly by Tomcat. They are deliberately thin — they declare the layout, the header, and which page-specific JavaScript file to load. The visible content area starts empty.
- **Server-rendered HTML fragments** under `cysec-platform-core/src/main/resources/templates/` are returned by Jersey REST endpoints (`@Produces(TEXT_HTML)` returning a `Viewable`). The page-specific JavaScript fetches them via XHR and injects them into the shell.

So a page lifecycle is: *Tomcat serves a shell → the shell's JS calls an API → the API returns HTML → the JS swaps it in*. Subsequent interactions repeat the second half of that loop without ever leaving the page.

For state-sensitive updates (a question form where the user is mid-input), the platform uses [morphdom](https://github.com/patrick-steele-idem/morphdom) to **merge** the new HTML into the existing DOM instead of replacing it wholesale. This preserves focus, scroll position, and form state across re-renders.

See [MVC](mvc) for how the server-side `Viewable` rendering is wired up.

# Tech stack

- **JSP** for templating, with **JSTL** (`<c:if>`, `<c:set>`, …) for control flow and **JSP tag files** under `WEB-INF/tags/` for reusable layout pieces.
- **Jersey MVC** (`org.glassfish.jersey.server.mvc.jsp.JspMvcFeature`) so REST endpoints can return rendered JSPs as `Viewable` responses. Templates are resolved from `/WEB-INF/classes/templates`.
- **Bootstrap 5.3.3** (CDN) for layout and components, with project-specific overrides in `public/css/bootstrap-customization.css`.
- **jQuery 3.7.1** (CDN) for DOM access and the most common XHR/DOM helpers (`$.load`, `$("#wrapper").html(...)`, …). New code often mixes jQuery with native `fetch` and `document.querySelector`.
- **morphdom 2.7.4** (CDN) for stateful DOM merging.
- **Font Awesome 4.7.0** (bundled under `public/font-awesome-4.7.0/`).

See [Tech Stack](tech-stack) for the rationale behind these choices.

# Typical flow

The dashboard is the clearest example.

1. **Initial navigation.** The browser requests `/app/index.jsp`. The JSP extends the `<t:layout>` tag, which renders the full HTML document — Bootstrap, jQuery, morphdom, custom CSS, the page header, and an empty `<div id="wrapper">`. The page also includes `app/js/dashboard.js`.

2. **First fetch.** On `window.load`, `dashboard.js` calls `getDashboard()`:

    ```js
    fetch(buildUrl("/api/rest/dashboard"), { credentials: "include" })
        .then(response => response.text())
        .then(html => $("#wrapper").html(html));
    ```

    On the server, the `Dashboard` resource produces `text/html` and returns `new Viewable("/dashboard/dashboard", model)`. Jersey resolves the template, JSP renders it, and the response body is the dashboard HTML fragment.

3. **User interaction.** When the user clicks *reset* on a coach, `dashboard.js` posts to `/api/rest/coaches/{id}/reset`, then re-runs `getDashboard()` to swap in the updated fragment. The page never navigates.

4. **Stateful partial re-render.** The coach page (`app/coach.js`) is the same pattern, but instead of `$("#wrapper").html(...)` it builds a detached `#wrapper` clone with the new HTML and calls `morphdom(currentWrapper, newWrapper, options)`. Form values, focus, and scroll are kept; only the parts that actually changed are touched in the DOM.

Data-only operations (create/edit/delete a user, update metadata, save an answer) use plain JSON over `fetch`. Only renderings of *visible content* go through the HTML-fragment path.

# Code structure

The frontend code lives in two places — the client-facing shells and assets are under `webapp/`, while the server-rendered fragments returned by REST endpoints live under `resources/templates/`.

```
cysec-platform-core/src/main/
├── webapp/
│   ├── index.html                 <- meta-refresh redirect to /app
│   ├── app/                       <- authenticated app pages (shells only)
│   │   ├── index.jsp              <- dashboard shell
│   │   ├── coach.jsp
│   │   ├── users.jsp
│   │   ├── badges.jsp
│   │   ├── js/                    <- one JS module per page
│   │   │   ├── dashboard.js
│   │   │   ├── coach.js
│   │   │   ├── users.js
│   │   │   ├── badges.js
│   │   │   └── redirect.js
│   │   └── assets/
│   ├── admin/                     <- admin shell + JS
│   ├── public/                    <- unauthenticated pages and shared resources
│   │   ├── css/                   <- shared stylesheets
│   │   ├── js/
│   │   │   ├── urlHandler.js      <- buildUrl() helper (context-aware URLs)
│   │   │   └── alert.js           <- displaySuccess/Warning/Error helpers
│   │   ├── signup/                <- public sign-up form
│   │   ├── resetPassword/         <- password reset flow
│   │   ├── fonts/
│   │   └── font-awesome-4.7.0/
│   ├── error/                     <- 400/401/403/404/500 pages (wired up in web.xml)
│   ├── assets/                    <- logos, icons, backgrounds, badges
│   └── WEB-INF/
│       ├── tags/                  <- reusable JSP tag files
│       │   ├── layout.tag         <- the global HTML skeleton
│       │   ├── header.tag         <- navbar tag
│       │   └── error.tag
│       └── templates/header/      <- per-instance header includes
│           ├── cysec.jsp          <- standard authenticated header
│           ├── admin.jsp          <- admin pages
│           └── smesec.jsp         <- public pages
└── resources/templates/           <- server-rendered fragments (Jersey MVC base)
    ├── dashboard/                 <- /api/rest/dashboard
    ├── coaching/                  <- /api/rest/coaches/.../render
    │   └── questions/             <- one JSP per question type
    ├── users/
    ├── admin/
    └── companies/
```

The `webapp/` tree is what the browser sees. The `resources/templates/` tree is what Jersey MVC resolves via `JspMvcFeature.TEMPLATE_BASE_PATH = /WEB-INF/classes/templates` — packaged inside the WAR but never served as static files.

# Conventions

When adding a new page, follow the existing pattern:

- **Shell JSP** in `webapp/app/` (or `webapp/admin/`). Use the `<t:layout>` tag, fill the `scripts` and `header` fragments, leave the body empty.
- **One JS file per page** in `webapp/app/js/`. Register an `init()` on `window.load` that calls `load()` (or equivalent), which fetches the rendered fragment and injects it into `#wrapper`. Use `buildUrl()` from `urlHandler.js` so the code works across instance contexts.
- **Rendered fragments** live in `resources/templates/<page>/`. The corresponding REST endpoint annotates the method `@Produces(MediaType.TEXT_HTML)` and returns `new Viewable("/<page>/<template>", model)`. See [MVC](mvc) for model construction and i18n.
- **Data-only endpoints** stay JSON (`@Produces(APPLICATION_JSON)`), called with `fetch` from the page's JS. Use them for create/update/delete and small queries that don't need HTML.
- **Stateful re-renders** (anything where the user might be typing) should merge with morphdom rather than wholesale-replacing `#wrapper`. `coach.js` is the reference implementation.
- **User feedback** uses `displaySuccess`, `displayWarning`, `displayError` from `alert.js` — not `window.alert()`.

# Related

- [MVC](mvc) — Jersey MVC setup, `Viewable`, model maps, and i18n through gettext.
- [Tech Stack](tech-stack) — why JSP, jQuery, and Bootstrap rather than a modern SPA stack.
- [API](api) — backend side of the REST endpoints the frontend calls.
