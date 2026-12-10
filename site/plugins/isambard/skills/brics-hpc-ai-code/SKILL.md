---
name: brics-hpc-ai-code
description: >
  Rules for using AI coding agents (such as Claude Code, Copilot, Cursor or
  Codex) responsibly with Bristol Centre for Supercomputing (BriCS)
  facilities, Isambard-AI and Isambard 3. Covers where an agent may run
  (never on a login node), not giving an agent a persistent SSH connection,
  credentials or unreviewed command execution, agents that submit, resubmit
  or poll jobs automatically, reviewing AI-generated code before it runs on
  BriCS systems, and the user's responsibility under the Acceptable Use
  Policy for what an agent runs. Use this skill when the user asks about
  setting up or using an AI agent with Isambard, or whether an automated or
  agent-driven workflow is allowed. For a specific task such as a job script,
  storage or a Python environment, use that task's Isambard skill instead.
license: Proprietary. See https://docs.isambard.ac.uk/policies/ for terms.
compatibility: >
  Designed for use with BriCS facilities (Isambard-AI Phase 1/2, Isambard 3
  Grace/MACS). The agent runs on the user's own machine; the user runs
  commands on Isambard over SSH or JupyterHub.
metadata:
  author: Bristol Centre for Supercomputing (BriCS)
  version: "2.1"
  source_url: https://docs.isambard.ac.uk/user-documentation/guides/using_ai_agents/
  supplementary_urls:
    - https://docs.isambard.ac.uk/policies/acceptable_use/
---

# BriCS HPC Responsible AI-Generated Code Skill

Rules for AI agents working with the Bristol Centre for Supercomputing (BriCS)
HPC facilities, and a map of which Isambard skill covers each task.

Source docs:

- https://docs.isambard.ac.uk/user-documentation/guides/using_ai_agents/
- https://docs.isambard.ac.uk/policies/acceptable_use/

---

## ⚠️ Critical Rules — AI Agents and Isambard

- **Never run an AI agent directly on an Isambard login node.** Login nodes have
  strict limits on CPU time and network connections, and agents open extra
  connections and long-lived background processes. This is Unacceptable Use
  under the Acceptable Use Policy. Keep the agent on the user's local machine.
- **Never hold a persistent connection to Isambard or execute commands without
  the user's review.** Recommend commands; the user copies them into their own
  terminal, checks them against the documentation, and runs them.
- **State the cumulative resource request of any job submissions you
  suggest.** A loop of `sbatch` calls, or an unbounded retry or resubmission
  script, can use up a project's node-hour budget quickly, and reviewing each
  command does not guarantee the total cost is noticed. Work out the total
  (number of jobs × nodes × walltime) and tell the user to check it against
  the project's remaining balance (see the `projects-and-accounting` skill).
- **Never ask for, accept, or store the user's Isambard password or SSH private
  key.**
- **Never bypass access controls, authentication, or policy restrictions** —
  including the 12-hour SSH certificate lifetime (e.g. via persistent
  `tmux`/`screen` sessions). Doing so violates the Access Terms. Do not use
  automation to recover from access or policy issues.
- **Remind the user they are responsible for what is run.** Flag any suggested
  command that may conflict with the Acceptable Use Policy.
- **Don't be the sole source of truth.** Point the user to the docs page for
  any important step so they can verify it.
- If unsure whether an agent workflow is permitted, tell the user to ask the
  helpdesk at https://support.isambard.ac.uk before proceeding (see the
  `getting-support` skill).

---

## Recommended workflow

1. The agent runs on the user's local machine.
2. The user connects to Isambard in the normal way, over SSH or JupyterHub.
3. The agent loads the Isambard skill for the task in hand (table below) and
   recommends commands or files.
4. The user reviews them against the documentation and runs them.

---

## Which skill to use

Load the skill that owns the task rather than answering from memory. Each
corresponds to a guide on docs.isambard.ac.uk.

| Task | Skill |
|---|---|
| Write, submit, monitor or debug a batch job; job arrays and dependencies; PENDING reasons; polling the queue | `slurm` |
| Jupyter or VS Code on a compute node; short interactive GPU sessions | `interactive-sessions` |
| Get access, install Clifton, SSH config, login-node limits | `login` |
| Where to put data, quotas, backups and retention, sharing files, SquashFS | `storage` |
| Copy data to, from or between systems and projects | `data-transfer` |
| Node hours, project allocation, what a job costs, project end | `projects-and-accounting` |
| Python environments, Conda/Miniforge, `uv`, pip, aarch64 wheels | `python` |
| PyTorch, JAX, TensorFlow, vLLM and other GPU ML packages | `ml-packages` |
| Multi-GPU or multi-node training and LLM serving | `distributed-training` |
| Modules, compilers, Cray Programming Environment, profilers | `modules` |
| CUDA, `nvcc`, NVIDIA HPC SDK | `cuda` |
| MPI, `srun --mpi`, mpi4py | `mpi` |
| NCCL and multi-node GPU communication | `nccl` |
| Podman-HPC and Apptainer containers | `containers` |
| Building software with Spack | `spack` |
| Errors, outages and raising a ticket | `getting-support` |

---

## Core Principles

Always follow these rules when generating or suggesting code for BriCS systems.

| Principle | Rule |
|---|---|
| **Shared resource respect** | Never generate code that runs heavy workloads directly on login nodes |
| **Accurate resource requests** | Always estimate realistic `--time`, `--gpus`, `--ntasks` in job scripts |
| **Storage awareness** | Use the correct storage area; never assume data persists after project end |
| **Policy compliance** | All generated code must be consistent with the BriCS Acceptable Use Policy |
| **Architecture awareness** | Isambard-AI and Isambard 3 Grace are **aarch64 (Arm64)**; MACS has mixed archs |
| **Verify before submit** | Always review AI-generated scripts before `sbatch`—especially resource flags |

---

## Agent workflows to catch

Mistakes agents make on Isambard. Each row names the skill with the details.

| Mistake | Instead | Details |
|---|---|---|
| Running the agent, or agent-launched work, on a login node | Run the agent locally; put compute in a job | `login` |
| Polling the queue in a tight loop, or with `watch squeue` / `squeue -i` | Check once, or use a job dependency or a reasonable polling interval | `slurm` |
| Using automation to recover from access or policy issues | Stop and tell the user; ask the helpdesk if unsure | `getting-support` |
| Keeping `tmux`/`screen` sessions alive on a login node | Run long work as a batch job | `login` |
| Hard-coding paths or using `/tmp` | Use the storage environment variables (`$SCRATCHDIR`, `$LOCALDIR`, …) | `storage` |
| Installing packages with `pip install --user` or into Conda `base` | Use an isolated environment | `python` |
| Assuming x86_64 binaries or wheels | Isambard-AI and Isambard 3 Grace are aarch64 | `python`, `ml-packages` |
| Raising a ticket during a known outage | Check https://status.isambard.ac.uk first | `getting-support` |

---

## Responsible AI-Generated Code Checklist

Before submitting any AI-generated code or job script to BriCS:

- [ ] **Resource requests are realistic** — `--time`, `--gpus`, `--ntasks` match your actual workload
- [ ] **No heavy computation on the login node** — all intensive work is inside a job script
- [ ] **Correct storage variable used** — large inputs/outputs go to `$SCRATCHDIR` or `$PROJECTDIR`, not `$HOME`
- [ ] **Architecture is correct** — code compiles/runs on aarch64 if targeting Isambard-AI or Isambard 3 Grace
- [ ] **Python packages are in a virtual environment** — not installed globally or with `--user`
- [ ] **No persistent sessions** — `tmux`/`screen` used only within a job, not left on login nodes
- [ ] **Quota checked** — storage usage is within limits before staging large datasets
- [ ] **Data backed up** — important results are copied off-system; nothing is assumed to persist
- [ ] **Policy compliance** — usage is consistent with the BriCS Acceptable Use Policy
- [ ] **Job output reviewed** — check `sacct` or output files after a job completes

---

## Further Reading

- Using AI agents with Isambard: https://docs.isambard.ac.uk/user-documentation/guides/using_ai_agents/
- Acceptable Use Policy: https://docs.isambard.ac.uk/policies/acceptable_use/
- Policies: https://docs.isambard.ac.uk/policies/
- Full documentation: https://docs.isambard.ac.uk/
- Support: https://support.isambard.ac.uk
- Service status: https://status.isambard.ac.uk
