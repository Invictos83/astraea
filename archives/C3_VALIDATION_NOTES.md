## Validator tests note

At C3 stage, form validation logic is tested indirectly via API tests.
After runtime lock and memory archiving, API tests are intentionally disabled.

Dedicated unit tests for form_validator are deferred to S4 stage,
when runtime entry point is reintroduced in a controlled manner.
