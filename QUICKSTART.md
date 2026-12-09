# QUICKSTART: 설치부터 홀에서 차가 달리는 것까지

버전 0.1.1-beta. 명령은 한 단계에 하나씩이고, 단계마다 "보여야 하는 것"을 적었다. 설치(2단계)는 내려받는 양 때문에
15~40분이 걸리고, 설치가 끝난 뒤 차가 달리는 것을 보기까지(3~5단계)는 5분 안팎이다.

## 0. 준비물

| 항목 | 필요한 것 |
|---|---|
| OS | Ubuntu 22.04 또는 24.04 (24.04에서 확인) |
| GPU | NVIDIA RTX, 메모리 12 GB 이상 권장 (16 GB에서 확인), 드라이버 535 이상 (`nvidia-smi`) |
| 프로그램 | `git`, `zstd`, `gcc`·`g++`·`make`(build-essential), Miniforge(또는 conda) |
| 디스크 | 40 GB 이상 빈 곳 |
| Docker | 레이싱 스택과 함께 돌릴 때만 (TUTORIAL 2장) |

sudo는 필요 없다. 위 프로그램이 없으면 먼저 설치한다(`sudo apt install git zstd build-essential`; 연구실 장비에는 있다).

저장소와 에셋을 받을 곳을 셸 변수로 둔다. GitHub 조직 `unicorn-racing`의 비공개 저장소(`sim`, `sim-assets` 등)를 받으면 초대받은 계정과
GitHub CLI(`gh auth login`)가 있어야 한다. 연구실 서버에서 받으면 주소는 연구실 공지를 본다.

```bash
export UR=<저장소 폴더: https://github.com/unicorn-racing, 또는 계정@서버:/경로/unicorn-racing>
export RELEASES=<서버에서 받을 때만: sim-assets-0.1.1-beta.tar.zst가 있는 폴더, 예) 계정@서버:/경로/releases>
```

## 1. 저장소 받기

```bash
mkdir -p ~/racing_ws && cd ~/racing_ws && git clone -q $UR/docs && python3 docs/tools/get_repos.py docs/repos.yaml --base $UR
```

보여야 하는 것: `[get_repos] sim ... @ v0.2.0` 한 줄과 커밋 번호.
`ls ~/racing_ws`에 `docs  sim`이 있다.

## 2. 설치 (15~40분)

```bash
bash sim/install.sh
```

conda 환경 `ur-isaac`을 새로 만들고 Isaac Sim 6.2.0, Isaac Lab v3.0.0(`~/racing_ws/IsaacLab`에 받음),
이 시뮬레이터(`sim`)를 넣는다. 환경 이름을 바꾸려면 앞에 `UR_ISAAC_ENV=<이름>`을 붙인다.
진행은 `[install hh:mm:ss] 1/5 ...` ~ `5/5` 줄로 나오고, 자세한 기록은 `~/racing_ws/install-ur-isaac.log`에 남는다.

보여야 하는 것: 마지막에 버전 표와 `done. Next: conda activate ur-isaac && ur-isaac check`.

```
  isaacsim         6.2.0.0
  isaaclab         28.0.0        (Isaac Lab 3.0.0의 패키지 번호)
  isaaclab_physx   8.0.0
  torch            2.11.0+cu130
  ur-isaac         0.2.0
```

## 3. 환경 켜기와 에셋 받기 (1분)

GitHub 릴리스에서 받을 때:

```bash
conda activate ur-isaac && cd ~/racing_ws && gh release download v0.1.1-beta --repo unicorn-racing/sim-assets -D releases \
  && ur-isaac fetch-assets $PWD/releases
```

연구실 서버의 릴리스 폴더에서 받을 때:

```bash
conda activate ur-isaac && ur-isaac fetch-assets $RELEASES
```

어느 쪽이든 차·센서 USD와 홀 트윈(USD, 텍스처, 물체) 묶음 15.5 MB를 복사하고 체크섬을 확인한 뒤 `~/.local/share/ur-isaac/assets`에 푼다.

보여야 하는 것: `archive sha256 ok`와 `84 files ok, version 0.1.1-beta`.

## 4. 점검 (1분)

```bash
ur-isaac check
```

GPU와 드라이버, Python, Isaac Sim과 Isaac Lab 버전, Isaac 안의 ROS 2, 에셋 체크섬, Docker, 디스크, CPU 부하를 본다.

보여야 하는 것: 마지막 줄 `READY: 0 failed, N warnings`. `[WARN] Docker`, `[WARN] RACESTACK`는 스택을 돌릴 때만 필요하므로
지금은 괜찮다. `[FAIL]`이 있으면 그 줄의 안내를 따르고, 모르겠으면 [sim의 FAQ](https://github.com/unicorn-racing/ur-isaac/blob/main/FAQ.md)를 본다.

## 5. 데모: 홀에서 차가 달린다 (2~3분)

```bash
ur-isaac demo
```

홀 트윈 v2 안에 덕트로 만든 타원 트랙(`hall_oval_v1`, 중심선 39.9 m)을 놓고, 실차에 맞춘 차(O3 변형 F: 맞춘 타이어,
구동계, 조향 서보)에 2D 라이다, Mid-360, IMU를 달아, 내장 순수추종(pure pursuit)이 중심선을 2 m/s로 60초 따라 달리게 한다.
레이싱 스택은 필요 없다.

보여야 하는 것 (처음에는 셰이더를 만드느라 시작까지 1~5분이 걸릴 수 있다):

```
[ros2_sim] ready: map=hall_oval_v1_ducts.yaml start=(14.45,1.91,1.32) dynamics=physx device=cpu sensors=scan,mid360,imu ...
[ros2_sim] t=   5.00s rtf=0.99 pose=( 12.98,  9.36,-3.13) v= 2.18 cmd=(2.00,0.04,fresh) ...
...
[demo] laps 3: [19.64, 19.025, 18.995]
[ur-isaac] simulator exited with 0 after 104 s
[ur-isaac] recorded: {"png": ".../topview.png", "gif": ".../topview.gif", "frames": 300}
[ur-isaac] 60.0 s simulated in 94 s (real-time factor 0.64), 129 m, top speed 2.19 m/s, laps 3 [19.64, 19.025, 18.995], duct contacts 0
[ur-isaac] results in /home/<계정>/racing_ws/ur-isaac-runs/demo-<날짜>-<시각>
```

랩 수와 시간은 거의 같게 나온다(덕트 접촉 0). `real-time factor`는 장비와 그때의 CPU 부하에 따라 0.3~1.0이다(다른 작업이 CPU를 많이 쓰면 낮다).

결과 폴더의 `topview.gif`(차를 따라가는 위에서 본 그림, 빨간 점이 2D 라이다), `topview.png`(달린 길, 속도 색):

![demo top view](img/demo_topview.gif)

창으로 보고 싶으면 `ur-isaac demo -- --viz kit` (`--` 뒤는 시뮬레이터에 그대로 넘어간다). `rtf`가 1보다 많이 작으면
다른 작업이 CPU를 쓰고 있는 것이다([KNOWN_ISSUES](https://github.com/unicorn-racing/ur-isaac/blob/main/KNOWN_ISSUES.md)).

## 다음

- 1부 시뮬레이터 세팅과 ROS 연동(토픽, RViz, 트랙, 센서, bag), 2부 스택 연결: `sim/TUTORIAL.md`
- 다른 스택을 붙일 때의 계약: `sim/docs/STACK_CONTRACT.md`
- 알려진 문제: `sim/KNOWN_ISSUES.md`, 자주 묻는 것: `sim/FAQ.md`
- 0.1.x(`racing-sim` 시절)에 설치했다면: `~/racing_ws/sim`에서 새 판을 받은 뒤 한 번 `conda activate racing-sim && pip uninstall -y unicorn-sim && pip install -e .`. 옛 환경 이름 `racing-sim`, 명령 `racing-sim`, `import unicorn_sim`, `RACING_SIM_ASSETS`, `~/.config/racing-sim`, `~/.local/share/racing-sim`은 0.2.x 동안 그대로 된다(UR-Isaac CHANGELOG 0.2.0).
- 지우기: `conda env remove -n ur-isaac && rm -rf ~/racing_ws ~/.local/share/ur-isaac ~/.config/ur-isaac`
