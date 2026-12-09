<!-- ur-header:start -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/unicorn-racing/.github/main/profile/assets/logo-dark.png">
    <img src="https://raw.githubusercontent.com/unicorn-racing/.github/main/profile/assets/logo-light.png" alt="UNICORN Racing" width="150">
  </picture>
</p>

<h1 align="center">UNICORN Racing · docs</h1>

<p align="center"><b>Start here: the simulator, the assets and the racing stack, installed in one go</b></p>

<p align="center">
  <img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-2ED47A?style=flat-square">
  <img alt="Isaac Sim: 6.2" src="https://img.shields.io/badge/Isaac%20Sim-6.2-76B900?style=flat-square&logo=nvidia&logoColor=white">
  <img alt="ROS 2: Jazzy" src="https://img.shields.io/badge/ROS%202-Jazzy-22314E?style=flat-square&logo=ros&logoColor=white">
  <img alt="version: 0.1.1-beta" src="https://img.shields.io/badge/version-0.1.1--beta-6E8BFF?style=flat-square">
</p>

<p align="center"><b>English</b> · <a href="README.ko.md">한국어</a></p>

<p align="center"><sub><a href="https://github.com/unicorn-racing/racestack">racestack</a> · <a href="https://github.com/unicorn-racing/ur-pit">ur-pit</a> · <a href="https://github.com/unicorn-racing/lidar2d-slam">lidar2d-slam</a> · <a href="https://github.com/unicorn-racing/ur-isaac">ur-isaac</a> · <a href="https://github.com/unicorn-racing/sim-assets">sim-assets</a> · <a href="https://github.com/unicorn-racing/sim2real">sim2real</a> · <b>docs</b></sub></p>

<p align="center">
  <img src="img/demo_topview.gif" alt="ur-isaac demo, top view" width="100%">
</p>

<p align="center"><sub><code>ur-isaac demo</code>: the car on the duct track in the hall twin</sub></p>

<table>
<tr>
<td width="33%" valign="top">

**🚀 QUICKSTART**<br>
Install in 15-40 minutes, first drive in about 5: <a href="QUICKSTART.md">QUICKSTART.md</a>.

</td>
<td width="33%" valign="top">

**🤖 For your agent**<br>
Give <a href="AGENT_SETUP.md">AGENT_SETUP.md</a> to Claude Code or Codex: it sets up Isaac and ROS and asks which stack to plug.

</td>
<td width="33%" valign="top">

**🗺️ Repositories**<br>
<code>repos*.yaml</code> lists every repository at the tested version; <a href="ROADMAP.md">ROADMAP.md</a> what comes next.

</td>
</tr>
</table>

<!-- ur-header:end -->


This is the guide repository of the organization that collects the simulator and tools for UNICORN, a 1:10 autonomous racing car.
The current version is **0.1.1-beta**, for sharing within the lab. A track is laid out with ducts inside a digital twin of the lab's
experiment hall. A car fitted to real-car logs carries the same sensors as the real car (2D LiDAR, Mid-360, IMU) and drives in
Isaac Sim. The racing stack used on the real car connects unchanged through ROS 2.

## Getting started

### With an agent

Paste this into a coding agent (Claude Code, Codex, etc.).

```text
Clone https://github.com/unicorn-racing/docs into ~/racing_ws/docs and read README.md.
Then follow AGENT_SETUP.md step by step. It does the same work as "By hand" (QUICKSTART.md).
Go to the next step only when the step's check shows what it says.
When done, show me that the sensor topics come out on ROS 2.
```

To hand the setup to a coding agent (Claude Code, Codex, etc.): give it **[AGENT_SETUP.md](AGENT_SETUP.md)** and say "Read this md and set up Isaac and ROS."
After it has checked the sensor topics, the agent asks whether to plug in the team stack racestack, plug in your own stack, or stop there.

### By hand

**Start: [QUICKSTART.md](QUICKSTART.md)** (install 15-40 minutes, then about 5 minutes to the first drive)

## Repositories

| Repository | Contents | How to get it |
|---|---|---|
| `docs` (this one) | Guide, QUICKSTART, repository lists (`repos*.yaml`), roadmap | `git clone` |
| `sim` (repository `ur-isaac`) | UR-Isaac simulator: RacingSim, car (UNICORN) and sensor configs, O3 car, hall and duct world, ROS 2 interface, `ur-isaac` command, TUTORIAL | `repos.yaml` |
| `sim-assets` | Car and sensor USD, Mid-360 scan pattern, hall twin USD, textures, object assets (61 MB) | Release bundle `sim-assets-0.1.1-beta.tar.zst` (15.5 MB) |
| `racestack` | Racing stack (Rust, Docker). Maintained by another project in this organization. Clone it into the folder `unicorn-rs`; it builds only if the lab's original stack [`HMCL-UNIST/unicorn-racing-stack`](https://github.com/HMCL-UNIST/unicorn-racing-stack) (public) is in the folder next to it. To get and build it: TUTORIAL 2-2 in `sim`, [racestack README](https://github.com/unicorn-racing/racestack#readme) | `repos-stack.yaml` (only when you plug in the stack; it fetches the two folders in that layout) |
| `sim2real` | Private research tools: vehicle model fitting, validation, real-car data processing, video → texture | `repos-research.yaml` |

```bash
python3 docs/tools/get_repos.py docs/repos.yaml [docs/repos-stack.yaml] --base <repository folder or URL>
```

`vcs import < docs/repos.yaml` (vcstool) also works.

Roadmap: [ROADMAP.md](ROADMAP.md). For problems, first read KNOWN_ISSUES.md and FAQ.md in `sim`.

License: all four repositories are MIT (`LICENSE`, Copyright (c) 2026 UNICORN Racing (HMCLab, UNIST)). Third-party material: `NOTICE.md` in each repository.
Asset sources: `PROVENANCE.md` in `sim` and `sim-assets`.
