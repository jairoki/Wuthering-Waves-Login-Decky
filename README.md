# Wuthering Waves Login Decky 1.0.0

**이 플러그인은 OpenAI의 ChatGPT를 사용해 제작했습니다.**  
**This plugin was created using ChatGPT by OpenAI.**

[설치용 ZIP 다운로드 · Download v1.0.0](https://github.com/jairoki/Wuthering-Waves-Login-Decky/raw/main/Wuthering-Waves-Login-Decky-v1.0.0.zip)

실험 버전입니다. Steam Deck에서 독립 실행 방식의 로그인 창 조정은 확인했습니다. Decky에 설치한 상태의 동작과 공지 창은 아직 검증하지 않았습니다.

Experimental build. The standalone login workaround was tested on Steam Deck. Decky integration and announcement dialogs remain unverified.

SteamOS 게임 모드에서 Steam판 명조(AppID 3513350)의 가려진 로그인 팝업을 중앙으로 옮기는 비공식 플러그인입니다. 같은 구조의 공지 창도 감지합니다. 계정 정보와 키 입력은 수집하지 않습니다.

1. [Decky Loader](https://github.com/SteamDeckHomebrew/decky-loader)를 설치합니다.
2. ZIP을 스팀덱의 Downloads에 저장합니다. Decky 설정에서 개발자 모드를 켜고 개발자 메뉴의 ZIP 설치 기능으로 선택합니다. 버전에 따라 메뉴가 다를 수 있습니다.
3. 명조를 실행하고 런처에서 게임 시작을 누릅니다. Decky 메뉴에서 상태와 이번 세션 조정 횟수를 확인할 수 있습니다.
4. 기존 wuwa-dialog.service가 있다면 중복 조정을 막기 위해 플러그인이 대기합니다. 전환하려면 데스크톱 모드에서 `systemctl --user disable --now wuwa-dialog.service`를 실행합니다. 기존 사용자만 해당합니다.
5. 제거는 Decky 설정의 플러그인 메뉴에서 합니다. 이미 이동한 창은 게임을 다시 열면 초기화됩니다. 이전 서비스를 다시 사용하려면 `systemctl --user enable --now wuwa-dialog.service`를 실행합니다.

## English

Unofficial SteamOS Game Mode utility for the Steam edition (3513350). Install this ZIP from the Decky developer menu. Auto-centering is on by default. The panel shows status and adjustment count. Sign in manually. Disable in the panel or uninstall via Decky settings and restart the game to reset window positions.

Requires /usr/bin/pgrep, xwininfo, xprop and xdotool. Only visible X11 dialogs with a full-screen intermediate parent and a matching game window are targeted. A running legacy wuwa-dialog.py pauses the plugin. Updates to the game or Gamescope may change this layout. Other stores, native Wayland dialogs and arbitrary announcements are not guaranteed. No game files are modified. Source files are included.


