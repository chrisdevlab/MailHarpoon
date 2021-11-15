# Roadmap
1. Split the dispatcher into adapters for SMTP, Slack, and a placeholder web3 notice bus.
2. Build a lightweight persistence layer so the CLI knows when a job last ran (SQLite/JSON file).
3. Add integration mocks for signing outbound alerts before they hit any real provider.
4. Introduce nightly digests powered by a schedule parser so I can script recurring stories for each recipient.
5. Publish status logs to a simple dashboard (even a static HTML snapshot) so I can share progress with others.

Every step stays small so I can stage real commits while keeping the persona of a solo developer.
