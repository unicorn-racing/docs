# unicorn-racing

1:10 자율주행 레이싱카 UNICORN의 시뮬레이터와 도구를 모은 조직의 안내 저장소다. 지금 버전은 연구실 공유용
**0.1.1-beta**: 실험 홀의 디지털 트윈 안에 덕트로 트랙을 깔고, 실차 기록으로 맞춘 차에 실차와 같은 센서(2D 라이다,
Mid-360, IMU)를 달아 Isaac Sim에서 달리게 하고, 실차에서 쓰는 레이싱 스택을 ROS 2로 그대로 붙인다.

![데모: 홀 트윈 + 덕트 타원 + O3 F 차](img/hall_overview.png)

**시작: [QUICKSTART.md](QUICKSTART.md)** (설치 15~40분, 그 뒤 첫 주행까지 5분 안팎)

코딩 에이전트(Claude Code, Codex 등)에게 맡길 때: **[AGENT_SETUP.md](AGENT_SETUP.md)** 를 주고 "이 md를 보고 Isaac이랑 ROS 세팅해 줘"라고 한다.
센서 토픽 확인까지 마친 뒤, 팀 스택 racestack을 붙일지, 쓰던 스택을 붙일지, 거기서 멈출지 에이전트가 묻는다.

## 저장소

| 저장소 | 내용 | 받는 법 |
|---|---|---|
| `docs` (이것) | 안내, QUICKSTART, 저장소 목록(`repos*.yaml`), 로드맵 | `git clone` |
| `sim` | 시뮬레이터: RacingSim, 차(UNICORN)·센서 설정, O3 차, 홀·덕트 월드, ROS 2 인터페이스, `racing-sim` 명령, TUTORIAL | `repos.yaml` |
| `sim-assets` | 차·센서 USD, Mid-360 스캔 패턴, 홀 트윈 USD, 텍스처, 물체 에셋 (61 MB) | 릴리스 묶음 `sim-assets-0.1.1-beta.tar.zst` (15.5 MB) |
| `racestack` | 레이싱 스택(Rust, Docker). 이 조직의 다른 프로젝트가 관리. 폴더 `unicorn-rs`에 받고, 옆 폴더에 연구실 원래 스택 [`HMCL-UNIST/unicorn-racing-stack`](https://github.com/HMCL-UNIST/unicorn-racing-stack)(공개)이 있어야 빌드된다. 받기·빌드: `sim`의 TUTORIAL 2-2, [racestack README](https://github.com/unicorn-racing/racestack#readme) | `repos-stack.yaml` (스택을 붙일 때만; 두 폴더를 그 배치로 받는다) |
| `sim2real` | 비공개 연구 도구: 차량 모델 맞춤, 검증, 실차 데이터 처리, 영상 → 텍스처 | `repos-research.yaml` |

```bash
python3 docs/tools/get_repos.py docs/repos.yaml [docs/repos-stack.yaml] --base <저장소 폴더 또는 URL>
```

`vcs import < docs/repos.yaml`(vcstool)도 된다.

로드맵: [ROADMAP.md](ROADMAP.md). 문제는 `sim`의 KNOWN_ISSUES.md와 FAQ.md를 먼저 본다.

라이선스: 네 저장소 모두 MIT (`LICENSE`, Copyright (c) 2026 UNICORN Racing (HMCLab, UNIST)). 제3자 것은 저장소마다 `NOTICE.md`,
에셋 출처는 `sim`·`sim-assets`의 `PROVENANCE.md`.
