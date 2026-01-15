This directory contains archived artifacts of Astreya.

The memory database (astraea_memory.db) was frozen
after completion of stage C3 to ensure deterministic
behavior, reproducibility of tests, and clean transition
to C4.

The memory is intentionally excluded from runtime.

Note:
API-level tests require a running FastAPI server and are
intentionally excluded at C3 stage, since runtime memory
is archived and server startup is forbidden by design.

C3 Test Policy

At C3 stage, the Astreya system operates without a running
FastAPI server. Runtime memory is archived and any attempt
to start the server is forbidden by design.

Therefore, API-level and HTTP-based tests are intentionally
excluded from C3 test runs.

These tests were executed and validated earlier and are
considered part of the frozen C2/C2+ contract.

## Project State

Current stable core stage: **C3**  
See: `archives/C3_FINAL_STATE.md`

⚠️ Project is currently frozen at C3 stage.  
See `C3_FREEZE.md` for details.
