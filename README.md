# skills.isambard.ac.uk

A curated collection of **AI agent skills** for Isambard HPC systems,
served at [skills.isambard.ac.uk](https://skills.isambard.ac.uk).

Agent skills are plain Markdown instruction files that teach AI coding
assistants (such as [Claude Code](https://claude.ai/code)) how to perform
specific tasks correctly in your environment. Loading a skill gives the
agent up-to-date, site-specific knowledge without you having to explain
the environment from scratch every session.

---

## Available Skills

| Skill | Description | URL |
|---|---|---|
| [Logging In](site/plugins/isambard/skills/login/SKILL.md) | Log in to Isambard-AI, Isambard 3 and BlueCrystal 5 over SSH with Clifton. Covers first-time portal setup, the UNIX short name, SSH certificates, login node rules and limits, and common login errors | `https://skills.isambard.ac.uk/plugins/isambard/skills/login/SKILL.md` |
| [Slurm](site/plugins/isambard/skills/slurm/SKILL.md) | Submit, monitor and manage HPC jobs on Isambard and BlueCrystal 5 using the Slurm workload manager | `https://skills.isambard.ac.uk/plugins/isambard/skills/slurm/SKILL.md` |
| [Python](site/plugins/isambard/skills/python/SKILL.md) | Install and manage Python environments on Isambard using Conda (Miniforge), uv, or Cray Python | `https://skills.isambard.ac.uk/plugins/isambard/skills/python/SKILL.md` |
| [Modules](site/plugins/isambard/skills/modules/SKILL.md) | Use the modules system, Cray Programming Environments, compiler wrappers (cc, CC, ftn), GNU and NVIDIA compilers, and profiling tools on Isambard, and GNU 12 and EESSI modules on BlueCrystal 5 | `https://skills.isambard.ac.uk/plugins/isambard/skills/modules/SKILL.md` |
| [Spack](site/plugins/isambard/skills/spack/SKILL.md) | Install, configure, and use Spack to build HPC software on Isambard-AI and Isambard 3, including the buildit config repository and targeting neoverse_v2 / aarch64 | `https://skills.isambard.ac.uk/plugins/isambard/skills/spack/SKILL.md` |
| [Containers](site/plugins/isambard/skills/containers/SKILL.md) | Run containers on Isambard using Podman-HPC and Apptainer. Covers image management, GPU access, and multi-node MPI/NCCL workloads over Slingshot 11 | `https://skills.isambard.ac.uk/plugins/isambard/skills/containers/SKILL.md` |
| [MPI](site/plugins/isambard/skills/mpi/SKILL.md) | Use MPI on Isambard with Cray MPICH or OpenMPI. Covers PMI types, srun --mpi flags, Slingshot 11 performance, and why mpirun/mpiexec must not be used | `https://skills.isambard.ac.uk/plugins/isambard/skills/mpi/SKILL.md` |
| [NCCL](site/plugins/isambard/skills/nccl/SKILL.md) | Use NCCL for multi-node GPU communication on Isambard-AI over Slingshot 11. Covers the brics/nccl module, aws-ofi-nccl plugin, building from source, and NCCL in containers | `https://skills.isambard.ac.uk/plugins/isambard/skills/nccl/SKILL.md` |
| [GPUs and CUDA](site/plugins/isambard/skills/cuda/SKILL.md) | Use GPUs and CUDA on Isambard-AI (NVIDIA GH200, sm_90). Covers cudatoolkit/nvhpc modules, compiling with nvcc, and CUDA forward compatibility via NGC containers or NVIDIA HPC SDK | `https://skills.isambard.ac.uk/plugins/isambard/skills/cuda/SKILL.md` |
| [Projects and Accounting](site/plugins/isambard/skills/projects-and-accounting/SKILL.md) | Understand node hour (NHR) accounting and manage projects on Isambard-AI and Isambard 3. Covers job charges, NHR versus GPU hours, checking budget and usage, project roles and membership, and requesting extensions | `https://skills.isambard.ac.uk/plugins/isambard/skills/projects-and-accounting/SKILL.md` |
| [Getting Support](site/plugins/isambard/skills/getting-support/SKILL.md) | Get help with Isambard-AI and Isambard 3 through the BriCS helpdesk. Covers checking service status and known issues first, raising a support ticket, and what to include in a ticket | `https://skills.isambard.ac.uk/plugins/isambard/skills/getting-support/SKILL.md` |
| [BriCS Responsible AI Code](site/plugins/isambard/skills/brics-hpc-ai-code/SKILL.md) | Rules for using AI coding agents responsibly with BriCS facilities: where an agent may run, reviewing AI-generated code before it runs, Acceptable Use Policy compliance, and which Isambard skill to use for each task | `https://skills.isambard.ac.uk/plugins/isambard/skills/brics-hpc-ai-code/SKILL.md` |
| [Data Transfer](site/plugins/isambard/skills/data-transfer/SKILL.md) | Transfer data to, from, and between BriCS Isambard facilities using scp/rsync over SSH, and the early-access data mover S3 staging service | `https://skills.isambard.ac.uk/plugins/isambard/skills/data-transfer/SKILL.md` |
| [Storage](site/plugins/isambard/skills/storage/SKILL.md) | Use storage on Isambard-AI and Isambard 3. Covers storage areas, quotas and checking usage, data retention, sharing data, packaging many-file datasets with SquashFS, and detecting the system with ISAMBARD_HOST | `https://skills.isambard.ac.uk/plugins/isambard/skills/storage/SKILL.md` |
| [Interactive Sessions](site/plugins/isambard/skills/interactive-sessions/SKILL.md) | Run Jupyter and VS Code on Isambard compute nodes. Covers JupyterHub on Isambard-AI Phase 2, JupyterLab over an SSH tunnel, custom Jupyter kernels, and VS Code remote tunnels | `https://skills.isambard.ac.uk/plugins/isambard/skills/interactive-sessions/SKILL.md` |
| [ML Packages](site/plugins/isambard/skills/ml-packages/SKILL.md) | Install and run GPU-accelerated machine learning packages on Isambard-AI. Covers PyTorch, TensorFlow, JAX, Flash-Attention and vLLM with pip, Conda or NGC containers, and AlphaFold 2 with ColabFold | `https://skills.isambard.ac.uk/plugins/isambard/skills/ml-packages/SKILL.md` |
| [Distributed Training](site/plugins/isambard/skills/distributed-training/SKILL.md) | Train, fine-tune and serve models across GPUs and nodes on Isambard-AI. Covers multi-node PyTorch DDP with srun and NCCL, LLM pre-training with Megatron Bridge, QLoRA fine-tuning, and vLLM serving with Ray | `https://skills.isambard.ac.uk/plugins/isambard/skills/distributed-training/SKILL.md` |

---

## Using a Skill

### Claude Code

Add the Isambard marketplace:

```
/plugin marketplace add https://github.com/isambard-sc/skills.isambard.ac.uk
```

Install the `isambard` plugin. It includes all the skills listed above.

```
/plugin install isambard@isambard-skills
```

Or add to your project's `.claude/settings.json` to enable automatically:

```json
{
  "extraKnownMarketplaces": {
    "isambard-skills": {
      "source": {
        "source": "url",
        "url": "https://skills.isambard.ac.uk/.claude-plugin/marketplace.json"
      }
    }
  },
  "enabledPlugins": { "isambard@isambard-skills": true }
}
```

Reload the plugin in the current session.

```
/reload-plugins
```

View skills provided by Isambard plugin:

```
/skills
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
  Skills
  17 skills · Space to cycle, Enter to save, / to search, t to sort, Esc to cancel

  ╭──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
  │ ⌕ Search skills…                                                                                                         │
  ╰──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
  ❯ 🔒 on         isambard:brics-hpc-ai-code · plugin · ~100 tok · locked by plugin
    🔒 on         isambard:containers · plugin · ~200 tok · locked by plugin
    🔒 on         isambard:cuda · plugin · ~190 tok · locked by plugin
    🔒 on         isambard:data-transfer · plugin · ~230 tok · locked by plugin
    🔒 on         isambard:distributed-training · plugin · ~280 tok · locked by plugin
    🔒 on         isambard:getting-support · plugin · ~110 tok · locked by plugin
    🔒 on         isambard:interactive-sessions · plugin · ~250 tok · locked by plugin
    🔒 on         isambard:login · plugin · ~230 tok · locked by plugin
    🔒 on         isambard:ml-packages · plugin · ~250 tok · locked by plugin
    🔒 on         isambard:modules · plugin · ~180 tok · locked by plugin
    🔒 on         isambard:mpi · plugin · ~170 tok · locked by plugin
    🔒 on         isambard:nccl · plugin · ~210 tok · locked by plugin
    🔒 on         isambard:projects-and-accounting · plugin · ~250 tok · locked by plugin
    🔒 on         isambard:python · plugin · ~150 tok · locked by plugin
    🔒 on         isambard:slurm · plugin · ~190 tok · locked by plugin
    🔒 on         isambard:spack · plugin · ~200 tok · locked by plugin
    🔒 on         isambard:storage · plugin · ~240 tok · locked by plugin

  Plugin skills are managed via /plugin

```

### Codex

Tested on Codex CLI `0.147.0`.

Add the Isambard plugin marketplace:

```isambard-session
$ codex plugin marketplace add isambard-sc/skills.isambard.ac.uk
Added marketplace `isambard-skills` from https://github.com/isambard-sc/skills.isambard.ac.uk.git.
Installed marketplace root: .../marketplaces/isambard-skills
```

Install the `isambard` plugin from the marketplace:

```isambard-session
$ codex plugin add isambard@isambard-skills
Added plugin `isambard` from marketplace `isambard-skills`.
Installed plugin root: .../isambard-skills/isambard/1.0.0
```

### Cursor

Tested on Cursor CLI `2026.08.04-aaa8809`.

Add the Isambard plugin marketplace:

```isambard-session
$ agent plugin marketplace add https://github.com/isambard-sc/skills.isambard.ac.uk
Fetching plugins from https://github.com/isambard-sc/skills.isambard.ac.uk...
✓ Added marketplace isambard-skills (1 plugin)
  isambard - AI agent skills for Isambard HPC systems
Tip: use /plugins in interactive mode to install plugins from this marketplace.
```

Run the Cursor `agent` CLI tool:

```isambard-session
$ agent
```

Install the `isambard` plugin from the marketplace:

```isambard-session
> /plugin marketplace list
 Marketplaces

 Global
    Cursor Plugin Marketplace • 223 plugins • 0 installed • Never indexed

 User
  → isambard-skills • 1 plugin • 0 installed • Last indexed 2026-08-11 14:14 UTC


 Enter for details • Esc to close

> [Press Enter]
```

```isambard-session
 Marketplace details / isambard-skills

 Scope: User
 Plugins: 1
 Installed: 1 (isambard)
 Indexing: Last indexed 2026-08-11 14:14 UTC
 Source: https://github.com/isambard-sc/skills.isambard.ac.uk

  → Browse plugins
    Remove marketplace

 Enter to select • Esc to go back

> [Press Enter]
```

```isambard-session
 Plugins Installed  Marketplace  (←/→ or tab to cycle)

 Install Plugins

 ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
 │ ⌕ isambard-skills                                                                                                                        │
 └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

 → isambard (isambard-skills) [installed]
   AI agent skills for Isambard HPC systems


 Enter for details • Esc to clear

> [Press Enter]
```

```isambard-session
 Plugins Installed  Marketplace  (←/→ or tab to cycle)

 Install Plugins

 ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
 │ ⌕ isambard-skills                                                                                                                        │
 └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

 → isambard (isambard-skills)
   AI agent skills for Isambard HPC systems


 Enter for details • Esc to clear

> [Press Enter]
```

```isambard-session
 Plugin details / isambard

 AI agent skills for Isambard HPC systems

 Marketplace: isambard-skills

 Skills: 17 (containers, cuda, data-transfer, distributed-training, brics-hpc-ai-code, getting-support, interactive-sessions, login, ml-packages, modules, mpi, nccl, projects-and-accounting, python, slurm, spack, storage)

  → Install for you (user scope)
    Install for all collaborators on this repository (project scope)

 Enter to select • Esc to go back

> [Press Enter]
```

### Antigravity

Tested on Antigravity CLI `1.1.12`.

Install the `isambard` plugin from the Isambard Skills repository: 

```isambard-session
$ agy plugin install https://github.com/isambard-sc/skills.isambard.ac.uk/site
$ agy plugin enable isambard
```

### OpenCode

Tested on OpenCode CLI `2.2.6` (V2) and `1.19.5` (V1).

OpenCode has no plugin marketplace. It loads skills from directories or
[HTTP catalogs](https://opencode.ai/docs/skills/) listed under `skills` in
`opencode.json`. Add this repository's skills catalog to
`~/.config/opencode/opencode.json` or your project's `opencode.json`:

For OpenCode 2:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["https://skills.isambard.ac.uk/plugins/isambard/skills/"]
}
```

For OpenCode 1, use the nested form:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": {
    "urls": ["https://skills.isambard.ac.uk/plugins/isambard/skills/"]
  }
}
```

Skills are downloaded from the catalog automatically on startup and
advertised to the model by ID (the IDs are the names in the skills table
above). Verify with:

```isambard-session
$ opencode run "List every skill ID available to you. Then call the skill tool with id 'slurm' and report the names of the files in its references/ directory."
Available skill IDs:

1. `brics-hpc-ai-code`
2. `containers`
3. `cuda`
4. `data-transfer`
5. `getting-support`
6. `modules`
7. `mpi`
8. `nccl`
9. `opencode`
10. `python`
11. `report`
12. `slurm`
13. `spack`

`slurm` skill `references/` directory files:
- `advanced.md`
- `troubleshooting.md`
```

(`opencode` and `report` are OpenCode built-in skills; the eleven other
IDs come from the catalog. OpenCode 1 lists them comma-separated.)

### Other agent-based tools

Paste the skill URL into the tool's context or skill configuration. The
raw Markdown content is served directly from this site.

---

## Repository Structure

```
.claude-plugin/
  marketplace.json           # Claude Code plugin marketplace catalog (points at ./site/plugins/isambard)
site/                        # All web-served content (GitHub Pages source)
  .claude-plugin/
    marketplace.json         # Claude Code plugin marketplace catalog (served publicly)
  plugins/
    isambard/
      .claude-plugin/
        plugin.json          # Plugin metadata (auto-discovers skills/)
      skills/
        index.json           # OpenCode HTTP skills catalog (generated, checked in)
        slurm/
          SKILL.md           # Slurm skill file (AgentSkills spec format)
        brics-hpc-ai-code/
          SKILL.md           # Responsible AI code / BriCS policy skill file (AgentSkills spec format)
  index.html                 # Public site landing page
  marketplace.json           # Simple skills index for other agent tools
  CNAME                      # Custom domain configuration
.github/
  agents/
    skills-agent.md          # Instructions for AI agents on creating skills
  workflows/
    static.yml                # Deploys ./site to GitHub Pages
    validate.yml               # CI checks: URL resolution, name/dir match, frontmatter schema
.vscode/
  settings.json              # Word-wrap settings for Markdown/.chatagent files
README.md                    # This file
```

---

## Contributing / Adding a New Skill

See [`.github/agents/skills-agent.md`](.github/agents/skills-agent.md)
for the full conventions on how skills are structured, named, and
registered in the marketplace.

For full Isambard documentation visit
[docs.isambard.ac.uk](https://docs.isambard.ac.uk).

---

## Licence

This repository is [REUSE][reuse]-compliant and follows the licensing of the
[Isambard documentation](https://docs.isambard.ac.uk/).
See [`LICENCE`](LICENCE) for the summary, [`REUSE.toml`](REUSE.toml) for the
licence of each file, and [`LICENSES/`](LICENSES/) for the licence texts.

- Skills and this README are [CC BY-SA 4.0][cc-by-sa]. Each skill states its licence in its `SKILL.md` `license` field.
- The `brics-hpc-ai-code` skill is the exception: it is proprietary (all rights reserved), as it declares.
- Code and tooling (workflows and scripts) are MIT.
- Agent helpers and configuration are CC0 1.0.

[reuse]: https://reuse.software/
[cc-by-sa]: https://creativecommons.org/licenses/by-sa/4.0/
