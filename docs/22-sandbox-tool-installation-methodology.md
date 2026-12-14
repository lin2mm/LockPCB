# Reproducible sandbox installation and execution method

**Status:** Evidence-backed method from the LockPCB KiCad 8 CI workflow. Tested in GitHub Actions on `ubuntu-24.04`; it is not a claim that every hosted sandbox has the same OS, network policy, privilege level, or package repositories.

## Summary

Do not stop at “this tool cannot be installed” until the environment and distribution channel have been checked. LockPCB proves a repeatable system-package workflow for KiCad 8: use an Ubuntu 24.04 runner, add the official KiCad 8.0 release PPA, install the application and its symbol/footprint library packages through APT, copy the supplied global library tables into the user config, validate the CLI major version, then run generation and checks via command-line tools. The board generator imports KiCad's `pcbnew` Python module from that installed package. Preserve logs and CAD outputs even when a quality gate fails.

This is a demonstrated CI recipe, not proof that arbitrary restricted sandboxes can access PPAs, have `sudo`, or install GUI applications. A hosted agent's outbound allowlist may be narrower than GitHub Actions'.

## Exact proven recipe

Source of truth: [`.github/workflows/kicad-ci.yml`](../.github/workflows/kicad-ci.yml), [`ci/run_ci.sh`](../ci/run_ci.sh), [`ci/check_kicad_major.py`](../ci/check_kicad_major.py), and [`ci/build_pcb.py`](../ci/build_pcb.py).

1. Start from a clean `ubuntu-24.04` GitHub Actions runner with a bounded job timeout (35 minutes in the checked workflow). Use noninteractive Debian package mode.
2. Install the repository-management helper, add the version-specific PPA, refresh indexes, and install the app and libraries:

   ```bash
   sudo apt-get update
   sudo apt-get install --no-install-recommends -y software-properties-common
   sudo add-apt-repository --yes ppa:kicad/kicad-8.0-releases
   sudo apt-get update
   sudo apt-get install --no-install-recommends -y kicad kicad-symbols kicad-footprints
   ```

3. Set up the per-user KiCad 8 global symbol and footprint tables from the package-provided templates. Fail early if either source table is missing:

   ```bash
   mkdir -p "$HOME/.config/kicad/8.0"
   test -s /usr/share/kicad/template/sym-lib-table
   test -s /usr/share/kicad/template/fp-lib-table
   cp /usr/share/kicad/template/sym-lib-table "$HOME/.config/kicad/8.0/sym-lib-table"
   cp /usr/share/kicad/template/fp-lib-table "$HOME/.config/kicad/8.0/fp-lib-table"
   ```

4. Run `bash ci/run_ci.sh`. It records command output and exit codes, verifies `kicad-cli version` has major version 8, then generates the schematic, runs ERC and a policy check, exports and audits the netlist, generates provisional footprints using `pcbnew`, runs board DRC and structural checks, and exports SVG/Gerber/drill outputs.
5. Keep diagnostics useful on failure: the workflow publishes reports in the Actions step summary, runs the diagnostic publisher with `if: always()`, and uploads reports/CAD/renderings as an artifact with `if: always()`. Do not turn reporting success into a quality-gate pass.
6. Only generated schematic/project/netlist are committed by the workflow, and only when the pin audit passes. DRC remains a hard failing command (`--exit-code-violations`); the script's DRC summary is diagnostic, not a waiver.

### Error-handling pattern

- Verify package-repository and package-install exit status; do not silently continue with a missing binary or fallback version.
- Check the CLI major version against the intended project version, then stop downstream CAD checks if schematic generation failed.
- Capture each tool's stdout/stderr and return code separately; append explicit `*_exit_code` summary lines.
- Run diagnostics, artifact upload, and error annotations even after earlier steps fail. Preserve the failure status for the overall job.
- Use the exported netlist as the source of truth for pad-to-net assignment and audit it against a manifest before generating board content.
- Treat downstream exports as artifacts for review only. ERC/DRC, routing, physical/electrical validation, and release review are distinct gates.

## What this proved, and what it did not

**Tested fact:** This repository's CI successfully installed and used KiCad 8 and its libraries on Ubuntu 24.04. The setup installed, version gate, schematic generation, ERC, netlist audit, and structural validation passed in run [49266536562](https://github.com/lin2mm/LockPCB/actions/runs/49266536562). After provisional geometry adjustments, its DRC still failed with 23 violations, including 27 unconnected items. The installation recipe works; the design is not thereby fabrication-ready.

**Not established:** That this workflow is portable to a no-sudo or offline sandbox; that all KiCad package revisions behave identically; GUI availability; manufacturing readiness; or that any other tool in the comparison matrix has been installed here using this specific approach.

## Applying the pattern to another tool

1. Identify the runtime OS and architecture, required privilege, and whether the tool has an official APT/PPA, signed vendor repository, Conda, PyPI, npm, or source-build distribution.
2. Prefer a version-pinned official package channel and documented dependency set; add repository signing/verification if the vendor supports it. Do not run opaque network installer scripts as root.
3. Separate installation, version probe, project generation, validation, and artifact export into individually logged steps.
4. Write a minimal end-to-end smoke test before investing in a large conversion; assert outputs exist and are non-empty.
5. Upload diagnostic artifacts on both pass and failure. Make the actual quality gate fail the job; never substitute “command ran” or “file exported” for correctness.
6. Mark a tool **tested** only after observing installation, version, a representative workload, and an independent quality check in the target environment. Otherwise list it as a candidate and state the unresolved access/privilege/runtime assumptions.

See [the index](README.md#sandbox-installation-and-tooling) and [the evidence/comparison matrix](23-tooling-evidence-and-comparison-matrix.md).
