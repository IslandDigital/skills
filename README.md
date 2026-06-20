# skills

Open-source agent **skills** by [IslandDigital](https://github.com/IslandDigital) — portable
`SKILL.md` packages compatible with the [agentskills.io](https://agentskills.io) standard, so
they run on [Hermes Agent](https://hermes-agent.nousresearch.com), Claude, and other compatible
runtimes.

Each skill lives in its own subfolder at the repo root.

## Skills in this repo

| Skill | What it does |
|-------|--------------|
| [`product-research-to-mvp`](./product-research-to-mvp) | Multi-phase product research → produces `discovery.md` and `build.md`: find the smallest MVP that delivers ~80% of competitors' value, with a human gate at every step. |

## Install (Hermes Agent)

This repo keeps skills at the root, so register it as a tap pointed at the root path:

```bash
hermes skills tap add IslandDigital/skills
# if it doesn't find the skills, set the tap path to repo root:
#   edit ~/.hermes/.hub/taps.json → {"repo": "IslandDigital/skills", "path": ""}
hermes skills install IslandDigital/skills/product-research-to-mvp
```

Or copy a skill straight in:

```bash
git clone https://github.com/IslandDigital/skills
cp -r skills/product-research-to-mvp ~/.hermes/skills/
```

## Repo layout

```
skills/
├── LICENSE
├── README.md
└── product-research-to-mvp/
    ├── SKILL.md            # the workflow + decision gates
    ├── references/
    │   └── templates.md    # discovery.md / build.md skeletons + all matrices
    ├── examples/           # a real run (WhatsApp ops hub): discovery.md + build.md
    ├── docs/
    │   └── hermes-agent-setup.md   # run it self-hosted on a local model
    └── harness/            # optional DIY reference harness (Ollama + Python)
```

## License

MIT © 2026 David Salami. See [LICENSE](LICENSE).
