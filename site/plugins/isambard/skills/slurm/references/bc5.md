# Slurm on BlueCrystal 5 (BC5)

Sources: https://docs.isambard.ac.uk/user-documentation/faqs/bc5-launch/ and
https://docs.isambard.ac.uk/specs/

BC5 uses Slurm in the same way as the Isambard systems, so the commands, polling
rules, arrays and dependencies in `SKILL.md` all apply. What differs is the
hardware: BC5 is an `x86_64` cluster of AMD EPYC nodes with NVIDIA A100 GPUs on
a few nodes. Ignore the Isambard partitions, QoS names, GH200 and Grace details
in `SKILL.md`.

## Critical Rules

1. **Choose a partition with `--partition`.** Without it, jobs go to `general`,
   which has no GPUs.
2. **GPU jobs need `--partition=gpu`.** Each `gpu` node has one A100, so request
   `--gpus=1` per node.
3. **Max walltime is 24 hours** on every partition. Always set `--time`.
4. **The `general` partition mixes two CPU generations.** Software built on a
   gen2 node with `-march=native` (or similar host-targeting options) can fail
   with an "illegal instruction" error on gen1 nodes. Either compile for the
   older CPU or pin the job to one generation with `--constraint`.

## Partitions

| Partition | Nodes | Per node | Max walltime | Use for |
|-----------|-------|----------|--------------|---------|
| `general` (default) | 371 | AMD EPYC, 32 cores, 128 GiB | 24h | General-purpose CPU work |
| `highmem` | 4 | AMD EPYC 7713, 56 cores, 448 GiB | 24h | CPU work needing a lot of memory |
| `gpu` | 4 | AMD EPYC 7713, 16 cores, 128 GiB, 1 × NVIDIA A100 | 24h | GPU work |

Partition details can change during early access. Check the live state with
`sinfo` (subject to the polling rules in `SKILL.md`) and the BC5 FAQ before
quoting node counts or limits to the user.

## Node generations in `general`

| Generation | CPU model | Nodes | Slurm feature |
|------------|-----------|-------|---------------|
| gen1 | AMD EPYC 7713 | 41 | `cpu_model:epyc-7713` |
| gen2 | AMD EPYC 9655 | 330 | `cpu_model:epyc-9655` |

By default a `general` job can land on either generation, and a multi-node job
can get a mix of both. Gen2 nodes support AVX-512; gen1 nodes do not. All
`highmem` and `gpu` nodes are gen1.

Pin a job to one generation when the software was compiled for a particular CPU
or the job needs consistent performance across nodes:

```bash
#SBATCH --constraint=cpu_model:epyc-9655
```

This can make the job wait longer, because fewer nodes are eligible. To list
each node's features:

```bash
sinfo --format="%N %f"
```

## Example job scripts

CPU job on the default `general` partition:

```bash
#!/bin/bash
#SBATCH --job-name=my_job
#SBATCH --output=my_job_%j.out
#SBATCH --nodes=1
#SBATCH --cpus-per-task=4
#SBATCH --time=01:00:00

hostname
```

GPU job:

```bash
#!/bin/bash
#SBATCH --job-name=my_gpu_job
#SBATCH --output=my_gpu_job_%j.out
#SBATCH --nodes=1
#SBATCH --partition=gpu
#SBATCH --gpus=1
#SBATCH --time=01:00:00

nvidia-smi --list-gpus
```

Large-memory job:

```bash
#!/bin/bash
#SBATCH --job-name=my_highmem_job
#SBATCH --output=my_highmem_job_%j.out
#SBATCH --nodes=1
#SBATCH --partition=highmem
#SBATCH --time=01:00:00

free --giga
```

## BC5 is in early access

Configuration is still being tuned, and the FAQ lists known issues and
workarounds. Before raising a ticket, check the BC5 FAQ's "Known issues and
workarounds" table, then see the `getting-support` skill.
