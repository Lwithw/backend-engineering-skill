# Structure and architecture

## Pick the simplest thing that works

| Style | What it means | Use it when |
|---|---|---|
| Layered | Handler, service, repository | Small app, mostly create/read/update/delete |
| Modular monolith | One deployable app split by business feature | Good default for most products |
| Hexagonal (ports and adapters) | Business logic talks to interfaces; databases and providers plug in | Rules are important, or outside systems may change |
| Microservices | Separately deployed services | Teams truly need independent deploys, scaling or fault isolation |

These can be combined: a modular monolith where one complex module is hexagonal is normal.

## Layered

```
src/
  main            # start the app, connect the pieces
  config/         # read and validate settings
  handlers/       # HTTP in and out only
  services/       # business rules
  repositories/   # database access
migrations/
tests/
```

## Modular monolith

```
src/
  main
  modules/
    users/
      api         # what other modules may call
      service
      repository
      tests/
    orders/
      ...
  platform/       # logging, database connection, config
migrations/
```

Rules:
- A module owns its tables. Others do not read or write them directly.
- Call another module through its public interface.
- Use events only when the caller does not need the answer now.

### Migrations per module

```
migrations/
  shared/     # database extensions and truly common tables
  users/
  orders/
```

- Each module changes only its own tables. Keep `shared/` very small.
- Every table, including shared ones, has a named owner. Shared tables are not a shortcut into another module's data.
- Make run order explicit. Check that the migration tool supports several folders; if not, use one folder with the module in each file name.
- Test all migrations together on an empty database.

### Keeping a later move to microservices possible

Separate folders help, but boundaries matter more:

- No direct reads, writes or joins across modules' tables. Go through the module's interface.
- Avoid foreign keys across modules; store the ID and check it in code. This gives up a database guarantee, so decide deliberately, and keep foreign keys inside a module.
- A transaction spanning modules is a warning: after a split it cannot stay one transaction.

Do not split until there is a real need.

## Hexagonal

```
src/
  domain/         # business rules, no framework or database imports
  application/    # use cases, and the ports (interfaces) they need
  adapters/
    inbound/      # HTTP, CLI, queue consumer
    outbound/     # database, payment provider, email
  main            # choose adapters and wire them together
```

Dependencies point inward:

```
HTTP handler -> use case -> domain
                   |
                   v
                 port  <- database adapter
```

A **port** is an interface describing what the business logic needs. An **adapter** is the code that does it with a real tool. Tests can plug in a simple in-memory adapter.

## Hexagonal module inside a modular monolith

```
modules/
  users/              # simple module: stays flat
    api
    service
    repository
  orders/             # important rules: hexagonal
    api               # what other modules may call
    domain/           # order, money, allowed state changes
    application/      # use cases such as place_order, and ports
    adapters/
      http/           # handlers
      database/       # repository implementations
      payments/       # external provider client
```

| Piece | Goes in |
|---|---|
| Entities, value objects, business rules | `domain/` |
| Use cases | `application/` |
| Repository and provider interfaces (ports) | `application/` |
| Their implementations | `adapters/` |
| HTTP handlers | `adapters/http/` |

Choose per module. Do not add these folders to a simple one.

## Habits that keep any structure healthy

- Handlers translate requests and responses. They hold no business rules.
- Repositories save and load. They do not decide policy.
- Keep request, database and domain objects separate when their jobs differ.
- Add an interface where it gives a real boundary or test seam, not for every class.
- Avoid circular imports, global mutable state and a `common` or `utils` dumping ground.
- Do not create empty folders for features that do not exist.
- Do not reorganise the whole repository while adding one feature.

## Record big decisions

For choices that are hard to reverse, write a short decision record: problem, decision, alternatives, consequences, how to undo it.
