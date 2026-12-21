# Modules and software on BlueCrystal 5 (BC5)

Sources: https://docs.isambard.ac.uk/user-documentation/faqs/bc5-launch/ and
https://docs.isambard.ac.uk/user-documentation/guides/mpi/mpi-bc5/

BC5 is an `x86_64` cluster with AMD EPYC CPUs. The modules guide behind
`SKILL.md` was written for the Isambard systems, so its Cray Programming
Environment, `brics/*` module and Arm (`aarch64`, `neoverse-v2`) advice is not
documented for BC5. Use what this file describes, and check with
`module avail` or `module spider <name>` before suggesting any other module.

## Critical Rules

1. **No modules are loaded at login.** Load what a build or job needs, and load
   it again in every job script.
2. **Modules are hierarchical: load the compiler first.** Modules built with
   a compiler, such as `openmpi4`, only appear in `module avail` once that
   compiler's module (`gnu12/12.2.0`) is loaded.
3. **Never suggest `-mcpu=neoverse-v2` or other Arm flags on BC5.** For the
   two CPU generations and `-march=native`, see the `slurm` skill's BC5
   reference.
4. **The user installs their own applications.** BC5 follows the same
   self-service software model as the other BriCS systems. Point users at
   EESSI first, then the `python`, `spack` and `containers` skills.

## Compiler and MPI modules

```bash
module load gnu12/12.2.0     # GNU 12 compilers
module load openmpi4/4.1.5   # OpenMPI, only visible once gnu12 is loaded
```

For building and running MPI programs on BC5, see the `mpi` skill.

## EESSI

BC5 provides EESSI (European Environment for Scientific Software
Installations): an externally maintained set of software, including build
tools, compilers and commonly used applications. Check whether software is
already in EESSI before helping a user build it: search the list at
https://www.eessi.io/docs/available_software/overview/.

```bash
module use /cvmfs/software.eessi.io/init/modules
module avail EESSI           # lists versions; (D) marks the default
module load EESSI/<version>
module avail                 # now lists the software that version provides
```

Don't assume the default version: read it from the `module avail EESSI`
output. Run the same `module use` and `module load` commands in every job
script that uses EESSI software:

```bash
#!/bin/bash
#SBATCH --job-name=eessi_job
#SBATCH --nodes=1
#SBATCH --time=00:10:00

module use /cvmfs/software.eessi.io/init/modules
module load EESSI/<version>
module load <software>

<command>
```

EESSI's own documentation: https://www.eessi.io/docs/
