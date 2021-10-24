# Architecture
MailHarpoon is structured around the following layers:

1. **Manifest loading** (`src/config.py`) - dataclasses describe a job, delivery targets, and the configuration surface.
2. **CLI bootstrapping** (`src/mailharpoon.py`) - parses user flags, wires a `MailHarpoonConfig`, and spins up logging.
3. **Dispatcher logic** - currently a simple renderer plus a dry-run placeholder, but the plan is to plug in SMTP and web3 adapters.
4. **Documentation & plans** (`docs/`) - capture every refinement so the repo reflects a real solo effort.

Most business logic lives in `mailharpoon.py` now, but future commits will carve dispatch responsibilities into separate modules.
