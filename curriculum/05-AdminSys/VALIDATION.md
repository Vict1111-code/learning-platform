# AdminSys — Source and curriculum validation log

**Updated:** 2026-11-05  
**Branch:** `feat/piscine-progressive-quests`  
**Status:** Six original statement/audit pairs, four illustrations and six study guides source-verified; strict CI passed; all 40 external links (including 14 VM archive links) HTTP reachable. VM binary integrity and Galaxy node reconciliation remain pending.

## Verified project inventory

Six actual project folders exist inside `05-AdminSys`: `linux`, `login`, `add-vm`, `connect`, `remote`, `scan`. Every folder contains the original subject `README.md` and canonical `audit/README.md`. The historical projected count **17** is not a verified filesystem or official Galaxy count.

| Subject | Official README SHA | Official audit SHA |
| --- | --- | --- |
| Linux | `c419b940ae6a055a09b65c5d7557b114eb842d28` | `174c79f9b8c184b1a3cb90838b3c0e31c3f08eac` |
| Login | `0c0fdf6ef8f7d199249695737e0be2bd0240c1b1` | `f4852ba1902910d9811b537d4fca9f2eeb6136d3` |
| Add VM | `f699ac3a71a782d59cb0ca8ca2cc834050b158b5` | `3cd59ba5f67952d70cce8696b7aa5320e566ce23` |
| Connect | `3b27e093101b8247355ed6b665d46aa0be078e15` | `de5c3188dce966506ff24d2ca0424bd24917d044` |
| Remote | `0c66e75c960e0a43f47371395d3e22108c5501cd` | `2418260667336527fe96b8103a7c9d2d3fec0e73` |
| Scan | `28cc87292a45f7a50f4e399b2665e881c732174a` | `17df2c97cf30faeda91e4c8d769bce026be88ae2` |

The six README blob SHAs and six audit blob SHAs matched `01-edu/public@master/subjects/<subject>/README.md` and matching canonical audits (**12/12 exact original Git SHA matches**). After enrichment, all six README original-text prefixes compared exactly with upstream (**6/6**); each has exactly one editorial section with all six required guide headings.

## Source assets

The current local images have these pinned blob SHAs in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json):

- `linux/tux.png`: `30b73cee7b23cc75f69943e966ae0a3882d933ef`
- `login/tron.jpg`: `0db8ea33b5f1da5c1441e8f99152f56b5bc45d1e`
- `scan/scan1.png`: `baff87f65cf83bc6fa1742482e508c729e9fbf53`
- `scan/scan2.png`: `6195dfd0946832a61be080d0d59a8b6172696f11`

These are **local repository blob references**, not download checks of the externally hosted VM appliances. The four source image SHA entries were **also checked against official upstream 01edu directory listings**; binary reads through a UTF-8-oriented GitHub file accessor are unsupported. The committed source-integrity script checks actual local bytes, and its GitHub Actions result must be recorded separately.

## Semantic and safety findings

- Linux audit requires virtualization installed, Debian boot under two minutes, console login and shutdown. The source duplicates its `Installation` heading; it is deliberately untouched.
- Login exercise uses intentionally weak fixed account passwords and historical example IP addresses, PIDs and inodes. Restrict such credentials to lab VMs; display real live values rather than memorize examples.
- Add VM teaches architecture-specific imported VMs and snapshots. The published UTM archive display label and linked filename differ (`01_add-vm` versus `01_add_vm`), requiring external verification.
- Connect intentionally duplicates IP addresses on machine1/machine2; change machine2 only, first static then DHCP, and verify packet loss decreases.
- Remote uses NAT localhost SSH forwarding, guest listener changes and UFW rules. Merely moving SSH off port 22 is not sufficient production hardening.
- Scan is restricted to two provided course-lab VMs. The original asks for `RRF-CONTROL>` while its audit uses different capitalization; preserve both.

## Editorial progression

Recommended [QUESTS.md](./QUESTS.md) sequence: Linux → Login → Add VM → Connect → Remote → Scan. These projects have distinct supplied training images; dependencies beyond the explicit source assumptions are editorial, **not verified Galaxy placement**. See [PREREQUISITES.md](./PREREQUISITES.md).

## Remaining acceptance

1. Add/run strict source+structure validation, regression tests and GitHub Actions integration. Check the real runner output before claiming success.
2. Check all local image blob bytes against pinned hashes and original upstream image hashes.
3. Verify current external learning-resource URLs, platform-specific VM archive names, availability and metadata; avoid executing arbitrary downloaded VM images.
4. Inspect current Galaxy catalog nodes and explain the historic count `17` versus the six local subjects. Preserve original instructions and audits regardless of historical link errors.

Curriculum documentation reconstruction does not imply the Linux guests, networks, SSH connections or scanning labs have actually been provisioned.

## Automated original and asset integrity gates — 2026-11-05

- Added [`scripts/validate_adminsys.py`](../../scripts/validate_adminsys.py) to check the **exact six-subject name roster**, original README prefixes, unchanged original peer audit Git hashes, exactly one learning guide with six required sections, valid editorial/nav local links, and **four pinned original binary image hashes**. Historical relative links, if any, are reported separately as original-source warnings, not silently rewritten.
- Added `scripts/test_adminsys_validators.py` with ten synthetic negative/positive regression scenarios: pristine fixture; mutated original statement; mutated peer audit; missing guide; missing guide section; broken editorial link; historical-link treatment; modified source image; substituted subject name; permissible editorial-only addition.
- Integrated both gates into `.github/workflows/validate-curriculum.yml` (commit `27befec`). The [first relevant GitHub Actions run](https://github.com/Vict1111-code/learning-platform/actions/runs/41979217621) recorded **success** for both AdminSys steps in its job summary at initial inspection; the overall workflow outcome should be verified separately.
- **Upstream image provenance:** Read upstream `01-edu/public/subjects/linux`, `login` and `scan` directory metadata; Git blob SHAs of all four images match the local pinned SHA entries. Source/audit original Git hashes matched upstream **12/12**, and the post-enrichment original prefix comparisons matched **6/6**.
- **Remaining:** Fetch source VM archive metadata (14 architecture-specific VM archive links may be large), verify current external documentation links and correct filenames, inspect official Galaxy named nodes before claiming the historic **17** planning count. Never extract/run untrusted VMs inside the source-integrity CI gate. No student VM setup or network scanning has been performed.


## External resource metadata verification — 2026-11-05

**Live verification completed:** [AdminSys resource audit 41980022835](https://github.com/Vict1111-code/learning-platform/actions/runs/41980022835) at commit `9be3dd8f0dbd05fbe8598c1dffe79574ec9d2e71` completed **successfully**. The runner's JSON summary lists **40 unique external references, 40 HTTP reachable**, including **14 architecture-specific course VM archive URLs**. This covers original instructions, canonical audits and new learning guides. No HTTP failures were observed in that run.

**Safety boundary:** The tool checks only URL and response metadata, using HEAD followed (for servers rejecting HEAD) by a **Range: bytes=0-0** request that deliberately does not read response bodies. It **did not download, verify checksums of, extract, launch, connect to or execute** any virtual-machine archives. An HTTP-reachable archive path is not proof that its potentially very large disk image is complete, authentic, supported on a particular host, or safe to run. Current status is therefore **link/metadata checked**, not **VM image integrity certified**.

The source's UTM Add VM link displays `01_add-vm.utm.zip` while the actual URL ends `01_add_vm.utm.zip`. The URL was among the reachable resources but the different display/remote filenames remain a historical source caveat; preserve the official text. Original credentials remain for disposable labs only.

**Reproducible gates:**

- `scripts/audit_adminsys_resources.py` inventories URLs from six source READMEs, canonical audits and editorial sections, classifies VM archive links, and optionally performs bounded HTTP checks without body downloads.
- `scripts/test_adminsys_resources.py` adds **six** synthetic regression tests for the correct track path, URL provenance/deduplication, normalization, VM archive classification, an expected HTTP error and read-only Range GET fallback.
- `.github/workflows/validate-curriculum.yml` runs the tests and deterministic offline inventory. [Curriculum validation 41980022863](https://github.com/Vict1111-code/learning-platform/actions/runs/41980022863) completed **successfully**, including source/audit/image hashes, all six guides, ten source-validator tests and six resource-auditor tests.
- `.github/workflows/audit-adminsys-resources.yml` runs actual network checks on relevant feature-branch updates or manual dispatch. It retains `adminsys-resource-audit.json` for 30 days as [artifact 13393462635](https://github.com/Vict1111-code/learning-platform/actions/runs/41980022835/artifacts/13393462635). Network errors are informational, so the curriculum provenance gate does not depend on remote service uptime.

**Remaining acceptance:** Confirm the actual download packages' compatibility/checksums in a controlled environment **only where justified**, inspect official Galaxy node names/placement against the historical plan of **17** and the six verified source subjects, and complete any outstanding exercise-by-exercise semantic/audit cross-checks. Avoid treating URL success as learner lab completion.

