# AGENT_SETUP: 코딩 에이전트가 읽고 실행하는 설치 지시서

> 사람이 할 일: 에이전트(Claude Code, Codex 등)에게 이 파일을 주고 "이 md를 보고 Isaac이랑 ROS 세팅해 줘"라고 말한다.
> 그 뒤에는 에이전트가 묻는 것에만 답하면 된다.

**에이전트에게.** 이 파일은 너에게 주는 지시다. UNICORN Racing 시뮬레이터(Isaac Sim 6.2 + Isaac Lab 3.0, 버전 `0.1.1-beta`)를
이 컴퓨터에 설치하는 일이다. 센서 토픽이 ROS 2로 나오는 것까지 확인한 다음, 사용자에게 주행 스택을 어떻게 할지 묻는다.
단계마다 "확인"에 적힌 것이 보여야 다음으로 간다. 사람이 읽는 같은 내용이 `QUICKSTART.md`, `sim/TUTORIAL.md`,
`sim/docs/STACK_CONTRACT.md`에 있다. 이 파일과 그 문서가 다르면 그 문서를 따르고, 다르다는 것을 사용자에게 알린다.

## 0. 규칙 (모든 단계에 적용)

1. **버전을 바꾸지 않는다.** Isaac Sim 6.2.0, Isaac Lab v3.0.0, Python 3.12, 저장소 태그(`sim` `v0.1.1-beta`, racestack `v0.1.0-beta`)는
   고정이다. 막혀도 다른 버전을 깔거나 `pip install -U`를 하지 않는다. `sim/KNOWN_ISSUES.md`와 `sim/FAQ.md`를 먼저 보고,
   그래도 안 되면 멈추고 사용자에게 보고한다.
2. **sudo, 드라이버, 시스템 패키지는 사용자에게 먼저 묻는다.** 설치 스크립트 자체는 sudo가 필요 없다.
3. **받은 저장소의 파일을 고치지 않는다.** 바꿀 것은 명령 옵션(`racing-sim demo -- <옵션>`)과 환경 변수로 바꾼다.
   고쳐야만 될 것 같으면 멈추고 묻는다.
4. **ROS 도메인을 따로 쓴다.** 같은 연구실 망의 다른 사람과 토픽이 섞이지 않게 `ROS_DOMAIN_ID`를 1~101 가운데 하나로 정한다.
   기본 97은 다른 사람도 쓴다. 사용자에게 정해 둔 번호가 있는지 묻고, 없으면 하나 골라 알린다. 아래의 `$DOMAIN`이 그 값이다.
5. **Isaac은 한 번에 하나만 띄운다.** 띄우기 전에 `nvidia-smi`(GPU 메모리 6 GB 이상 비어 있나)와 `uptime`(부하)을 본다. 다른 작업이
   GPU나 CPU를 많이 쓰면 사용자에게 알리고 기다릴지 묻는다. 끝난 시뮬레이터는 반드시 끈다.
6. **오래 걸리는 단계는 미리 말한다.** 설치 15~40분, 스택 빌드 약 10분. 그동안 기록 파일을 보며 진행을 알린다.
7. **조직 저장소에 push하지 않는다.** 읽기 권한만 있다.

## 1. 준비 확인 (1분)

```bash
uname -a; lsb_release -ds; nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
df -h ~ | tail -1; command -v git zstd gcc make conda gh docker; uptime
```

확인:
- Ubuntu 22.04 또는 24.04, NVIDIA RTX, 드라이버 535 이상, GPU 메모리 12 GB 이상 권장, 홈에 40 GB 이상 빈 곳.
- `git zstd gcc make conda`가 있다. 없으면 사용자에게 알린다(`sudo apt install git zstd build-essential`, conda는 Miniforge).
- `gh`가 있다(에셋 내려받기에 쓴다). 없으면 사용자에게 설치를 묻는다(https://cli.github.com).
- `docker`는 3단계(스택)에서만 필요하다. 지금 없어도 된다.

## 2. 시뮬레이터와 ROS 2 (QUICKSTART + TUTORIAL 1부)

### 2-1. 저장소 접근

시뮬레이터와 에셋 저장소(`sim`, `sim-assets`)는 GitHub 조직 `unicorn-racing`의 **비공개** 저장소다. 사용자의 GitHub 계정이 조직 구성원이어야 받을 수 있다.

```bash
gh auth status && git ls-remote https://github.com/unicorn-racing/sim-isaac.git v0.1.1-beta
```

확인: 태그 한 줄이 나온다. 실패하면 멈추고 사용자에게 둘 중 하나를 부탁한다. 조직 초대를 수락하는 것(GitHub 알림 또는 메일), 또는
`gh auth login` 후 `gh auth setup-git`.

### 2-2. 받기

```bash
mkdir -p ~/racing_ws && cd ~/racing_ws
git clone -q https://github.com/unicorn-racing/docs
python3 docs/tools/get_repos.py docs/repos.yaml --base https://github.com/unicorn-racing
```

확인: `[get_repos] sim ... @ v0.1.1-beta`가 찍히고, `ls ~/racing_ws`에 `docs  sim`이 있다.

### 2-3. 설치 (15~40분)

```bash
cd ~/racing_ws && bash sim/install.sh
```

conda 환경 `racing-sim`을 새로 만든다. 이미 같은 이름의 환경이 있으면 지우지 말고 사용자에게 묻는다. 다른 이름을 쓰려면
`RACING_SIM_ENV=<이름> bash sim/install.sh`이고, 아래의 `racing-sim`도 그 이름으로 바꾼다. 진행은 `~/racing_ws/install-racing-sim.log`에 남는다.

확인: 마지막에 버전 표(`isaacsim 6.2.0.0`, `isaaclab 28.0.0`, `unicorn-sim 0.1.1b0` 등)와 `done. Next: ...`가 나온다.

### 2-4. 에셋 (1분)

에셋(차·센서·홀 USD)은 저장소가 아니라 `sim-assets` 저장소의 릴리스 파일이다.

```bash
cd ~/racing_ws && mkdir -p releases
gh release download v0.1.1-beta --repo unicorn-racing/sim-assets -D releases
eval "$(conda shell.bash hook)" && conda activate racing-sim
racing-sim fetch-assets ~/racing_ws/releases
```

확인: `archive sha256 ok`와 `84 files ok, version 0.1.1-beta`. 에셋은 `~/.local/share/racing-sim/assets`에 풀리고,
위치가 `~/.config/racing-sim/config.yaml`에 적힌다.

### 2-5. 점검과 데모 (5분)

```bash
racing-sim check
racing-sim demo --domain $DOMAIN
```

확인:
- `check`의 마지막 줄이 `READY: 0 failed, N warnings`다. `[WARN] Docker`, `[WARN] RACESTACK`는 지금은 괜찮다.
  `[FAIL]`이 있으면 그 줄의 안내를 따른다.
- `demo`가 60초 달리고 `laps 3`, `duct contacts 0`을 찍는다. 처음에는 셰이더를 만드느라 시작까지 1~5분 걸릴 수 있다.
  `real-time factor`가 0.5보다 낮으면 CPU 부하를 사용자에게 알린다.

### 2-6. ROS 2 센서 토픽 확인 (5분)

시뮬레이터를 차가 서서 기다리는 상태로 띄운다(백그라운드, 기록 파일로):

```bash
racing-sim demo --domain $DOMAIN --seconds 600 --speed 0 --record "" > ~/racing_ws/sim_idle.log 2>&1 &
```

`sim_idle.log`에 `[ros2_sim] ready`가 나올 때까지 기다린다. 그다음 ROS 2 Jazzy로 확인한다. 호스트에 ROS 2 Jazzy가 있으면
`RMW_IMPLEMENTATION=rmw_cyclonedds_cpp`, `ROS_DOMAIN_ID=$DOMAIN`을 맞추고 그대로 쓴다. 없으면 Docker로 한다.
공식 이미지 `ros:jazzy-ros-base`에는 CycloneDDS와 `ackermann_msgs`가 없으므로 컨테이너 안에서 깐다(1분).

```bash
docker run --rm --network host --ipc host -e RMW_IMPLEMENTATION=rmw_cyclonedds_cpp -e ROS_DOMAIN_ID=$DOMAIN \
  ros:jazzy-ros-base bash -c 'apt-get update -qq && apt-get install -y -qq ros-jazzy-rmw-cyclonedds-cpp ros-jazzy-ackermann-msgs >/dev/null
  source /opt/ros/jazzy/setup.bash
  ros2 topic list -t
  timeout 6 ros2 topic hz /scan; timeout 6 ros2 topic hz /livox/lidar
  ros2 topic echo --once /scan --no-arr | head -12
  timeout 4 ros2 run tf2_ros tf2_echo map laser
  timeout 4 ros2 topic pub -r 20 /vesc/ackermann_cmd ackermann_msgs/msg/AckermannDriveStamped "{drive: {speed: 0.5, steering_angle: 0.0}}"'
```

확인:
- 토픽 목록에 `/scan`, `/livox/lidar`, `/imu/data`, `/livox/imu`, `/car_state/odom`, `/vesc/odom`, `/tf`, `/tf_static`, `/map`,
  `/vesc/ackermann_cmd`가 있다.
- `/scan`이 40 Hz 가까이, `/livox/lidar`가 10 Hz 가까이 나온다(CPU가 바쁘면 그 비율만큼 낮다).
- `/scan`의 `frame_id: laser`, 빔 1081개. `tf2_echo`가 `Translation: [x, y, 0.127]`.
- 명령을 보내는 동안 `sim_idle.log`의 상태 줄이 `cmd=(0.50,0.00,fresh)`가 되고 `v`가 0.5 근처, 멈추면 0.25초 뒤 `stale`.

**여기까지가 1단계다.** 시뮬레이터는 띄워 둔 채로 3절로 간다(스택을 붙이지 않기로 하면 끈다).

## 3. 사용자에게 묻는다: 주행 스택을 어떻게 할까

2절의 결과를 짧게 보고한 다음, 아래를 그대로 묻는다. 답을 받기 전에는 아무것도 설치하지 않는다.

> 시뮬레이터와 ROS 2 센서 토픽 확인까지 끝났습니다. 주행 스택은 어떻게 할까요?
> 1. **팀 스택 racestack을 붙인다.** Docker와 Rust가 필요하고, 받고 빌드하는 데 약 10분, 디스크 약 7 GB를 씁니다.
> 2. **내가 쓰던 스택을 붙인다.** 스택이 있는 곳과 띄우는 방법을 알려 주시면, 시뮬레이터 쪽 옵션으로 토픽을 맞춥니다.
> 3. **여기서 멈춘다.** 시뮬레이터만 씁니다.

### 3-A. racestack을 붙인다 (TUTORIAL 2부)

**폴더 배치가 중요하다.** racestack은 `~/racing_ws/unicorn-rs`라는 **진짜 폴더**에 두고, 바로 옆에 연구실 원래 스택
`~/racing_ws/unicorn-racing-stack`(공개)이 있어야 한다. symlink로 이름만 맞추면 빌드가 실패한다. `repos-stack.yaml`이 이 배치로 받는다.

```bash
docker ps >/dev/null && command -v cargo          # 둘 다 돼야 한다. 안 되면 사용자에게 알린다(Docker 그룹, rustup)
cd ~/racing_ws && python3 docs/tools/get_repos.py docs/repos-stack.yaml --base https://github.com/unicorn-racing
cd unicorn-rs
docker build -t unicorn-rust:jazzy docker/
cargo build --release
docker/run.sh ros/install.sh
docker/run.sh env CARGO_TARGET_DIR=/work/unicorn-rs/target/slam-ros bash ros/slam_install.sh
cd ~/racing_ws && export RACESTACK=~/racing_ws/unicorn-rs && racing-sim check
```

확인: `get_repos`가 `unicorn-rs`(태그 `v0.1.0-beta`)와 `unicorn-racing-stack: 8ce1ea5`를 받는다. `ros/install.sh` 끝에
`installed 53 nodes`, `slam_install.sh` 끝에 `installed into .../target/slam-ros/prefix`. `racing-sim check`에 `[OK] Docker`,
`[OK] stack image`, `[OK] RACESTACK`가 나온다.

2절의 대기 시뮬레이터를 끈 다음 연결을 확인한다. 스택 명령은 도메인을 환경 변수 `DOMAIN`으로 받는다.
`SENSORS=scan,imu`를 꼭 붙인다. 기본값에는 Mid-360이 들어 있는데 racestack은 그것을 쓰지 않는다. 그런데 Mid-360이 시뮬레이터 1초에
약 0.21초를 써서, 기계를 다른 일과 나눠 쓰면 실시간을 놓친다.

```bash
SENSORS=scan,imu DOMAIN=$DOMAIN racing-sim stack check runs/stack_check 25      # 1분: 시뮬레이터 + 스택 컨테이너, 대본 운전자가 25초
```

확인: `[ros2_sim] ready`, 끝에 `[run] results in .../runs/stack_check`.

사용자가 원하면 실차와 같은 순서 전체를 돌린다(약 8분, 지도 → 레이스라인 → 자기 위치 추정으로 레이스):

```bash
SENSORS=scan,imu DOMAIN=$DOMAIN racing-sim stack all runs/stack_all
```

확인: `[stack] 1/5` ~ `5/5`, `runs/stack_all/laps.md`에 랩 20~21초.

**결과를 읽기 전에 `laps.md`의 `RTF`와 `late steps` 열부터 본다.** `RTF`가 0.97보다 낮거나 `late steps`가 수십 개를 넘으면, 시뮬레이터가
실시간을 놓친 런이다. 그 런의 접촉과 SLAM 오차는 결과로 읽지 않는다. 사용자에게 부하(`uptime`, `nvidia-smi`)를 알리고, 한가할 때 다시
돌릴지 묻는다. 실시간을 지킨 런에서도 타원이 대칭이라 위치 추정이 닮은 자리로 뛰어 덕트에 닿을 수 있다. 이것은 알려진 문제이니
(`sim/KNOWN_ISSUES.md`), 닿았다는 것과 그 런의 `RTF`·`late steps`를 함께 보고하고 고치려 들지 않는다.

### 3-B. 사용자의 스택을 붙인다 (STACK_CONTRACT)

먼저 `sim/docs/STACK_CONTRACT.md`를 처음부터 끝까지 읽는다. 그다음 사용자에게 아래를 묻는다. 코드를 읽어 알 수 있는 것은 읽어서
채우고, 모르는 것만 묻는다.

1. 스택이 있는 곳, ROS 2 배포판(Jazzy가 아니면 메시지 호환을 사용자와 확인), 띄우는 명령(launch 파일, Docker 여부).
2. 스택에 자체 시뮬레이터(`gym_bridge`, `f1tenth_gym_ros` 등)가 있나. 있으면 끄는 방법(launch 인자 등).
3. 위치를 무엇으로 쓰나: 시뮬레이터의 참값(`/car_state/odom`, TF `map → base_link`), 또는 스택 자신의 위치 추정.
4. 스택이 받는 토픽 이름과 내는 명령: 스캔, 오도메트리, IMU, 최종 명령(`AckermannDriveStamped`인가, 주기는 0.25 s보다 짧은가).
5. `base_link`와 센서 frame 이름. 스택이 `base_link → laser` 같은 정적 TF를 직접 내나.
6. 지도: 어느 트랙에서 달릴까. 덕트 타원(`--track`), 또는 스택의 지도 파일(`--map <yaml> --start x,y,yaw`).

맞추는 방법: 스택은 고치지 않고 **시뮬레이터 옵션으로** 맞춘다. `racing-sim demo --domain $DOMAIN --speed 0 --seconds 600 -- <옵션>`에
`--scan-topic`, `--odom-topic`, `--wheel-odom-topic`, `--drive-topic`, `--initialpose-topic`, `--no-map-tf`, `--no-laser-tf`,
`--map`, `--start`, `--no-map-publish`를 쓴다(뜻은 STACK_CONTRACT 1~5절, 전체 목록은
`python sim/scripts/ros2_sim.py --help`). 스택 쪽 launch 인자만으로 안 되는 것(토픽 이름이 코드에 박힌 것 등)은 고치기 전에
사용자에게 묻는다. 스택은 같은 `ROS_DOMAIN_ID=$DOMAIN`, `RMW_IMPLEMENTATION=rmw_cyclonedds_cpp`, `use_sim_time:=false`로 띄우고,
Docker면 `--network host --ipc host`를 쓴다.

확인: STACK_CONTRACT 7절 점검표를 한 줄씩 확인한다. 마지막 줄(`ros2 topic hz /vesc/ackermann_cmd`가 스택의 제어 주기로 나오고,
시뮬레이터 상태 줄의 `cmds=`가 늘고 `cmd=(...,fresh)`)까지 되면 붙은 것이다.

## 4. 끝낼 때 보고

사용자에게 아래를 짧게 보고한다.

- 한 것과 결과: 설치한 버전 표, `check` 결과, 데모의 랩과 접촉, 토픽 주기, (스택을 붙였으면) `stack check`나 `laps.md`의 결과.
- 쓴 값: `ROS_DOMAIN_ID`, conda 환경 이름, 폴더(`~/racing_ws`), 시뮬레이터에 준 옵션.
- 다시 띄우는 명령 한두 줄. 예: `conda activate racing-sim && racing-sim demo --domain $DOMAIN`.
- 막힌 것과 하지 않은 것. 추측은 추측이라고 쓴다.
- 지우는 법: `conda env remove -n racing-sim && rm -rf ~/racing_ws ~/.local/share/racing-sim ~/.config/racing-sim`
  (racestack을 받았으면 Docker 이미지 `unicorn-rust:jazzy`도 `docker rmi`로 지운다).

문제를 알릴 곳: 이 조직의 `sim` 저장소 담당자. 보고에 `sim_idle.log`나 결과 폴더의 `summary.json`을 붙이면 된다.
