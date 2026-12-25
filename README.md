# Epson Photo+ 4.0.4.0 (macOS) 시작 속도 개선 패치

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![macOS](https://img.shields.io/badge/macOS-Apple%20Silicon%20%2F%20Rosetta%202-000000?logo=apple&logoColor=white)
![Target](https://img.shields.io/badge/Epson%20Photo%2B-4.0.4.0-003399)

Apple Silicon(Rosetta 2) 맥에서 **Epson Photo+ 4.0.4.0** 실행 시 스플래시 화면에서 오래 멈추는 문제를 줄여주는 **비공식 패치 스크립트**입니다.
터미널 명령어를 몰라도 **더블클릭 → 번호 선택 → 비밀번호 입력**만으로 설치하고 언제든 원본으로 되돌릴 수 있습니다.

[다운로드](#다운로드) · [속도 개선 결과](#속도-개선-결과) · [설치 방법](#설치-방법) · [참고 사항](#참고-사항)

> [!NOTE]
> Epson 원본·수정 바이너리는 포함되어 있지 않습니다. 내 맥에 설치된 공식 `4.0.4.0` 앱의 해시를 검증한 뒤 필요한 바이트만 로컬에서 수정하며, 원본은 자동으로 백업됩니다. Seiko Epson Corp.과 무관합니다.

---

## 다운로드

1. **Epson Photo+ `4.0.4.0`** — [EpsonPhotoPlus_404_21.dmg 바로 다운로드](https://www.epson.jp/dl_soft/file/44474/EpsonPhotoPlus_404_21.dmg) *(공식 서버 · 한국어 지원 · 이미 `4.0.4.0`이면 생략)*
2. **패치 파일** — [Epson-PhotoPlus-Patch-4.0.4.0.zip (Releases)](https://github.com/onemorething3d/epson-photoplus-macos-patch/releases/latest)

## 속도 개선 결과

| 단계 | 설명 | 메인 창 표시 |
| --- | --- | --- |
| 원본 | Epson 기본 상태 | **1분 이상** |
| **1번 · 1차 패치** *(권장)* | 서버 연결 대기 단축 + 시작 체크 3종 우회 | **약 21.2초** |
| **2번 · 2차 패치** *(선택)* | 1차 + 시작 시 프린터 초기화 대기 생략 | **약 5.66초** |

<sub>* Apple Silicon / Rosetta 2 실측 기준 (환경·프린터에 따라 차이가 있을 수 있습니다).</sub>

## 설치 방법

1. **Epson Photo+를 종료**합니다 (`Cmd + Q`).
2. ZIP 압축을 풀고 **`Epson Photo+ 패치.command`** 를 **더블클릭**합니다.
3. 열린 창에서 **`1`** 을 입력하고 `Enter`를 누릅니다. *(며칠 써 보고 괜찮으면 다시 열어 `2` 선택, 복구는 `3`)*
4. 맥 로그인 비밀번호를 입력하고 `Enter`를 누릅니다. *(보안상 글자나 `*` 표시가 보이지 않아도 정상입니다)*
5. `✅ 작업이 완료되었습니다`가 뜨면 창을 닫고 Epson Photo+를 실행합니다.

> [!TIP]
> **"확인할 수 없는 개발자" 경고가 뜰 때**
> - **macOS 15 (Sequoia) 이상**: `시스템 설정 → 개인정보 보호 및 보안` 맨 아래 **`확인 없이 열기`** 클릭
> - **macOS 14 이하**: 파일 **우클릭 → 열기 → 열기** 클릭

## 설치 가이드 이미지

![Epson Photo+ 4.0.4.0 쉬운 설치 가이드](./%EC%84%A4%EC%B9%98%EA%B0%80%EC%9D%B4%EB%93%9C.png)

## 참고 사항

- **지원 버전**: **`4.0.4.0` 전용**입니다. 버전이나 파일 해시가 다르면 아무것도 수정하지 않고 중단됩니다.
- **1차 패치 시 생략되는 기능**: 시작 시 템플릿 업데이트 확인, Epson 공지, 설정(`config.json`) 자동 갱신.
- **2차 패치 확인 권장**: 적용 후 템플릿을 열어 **인쇄 화면 진입 및 실제 출력**이 정상인지 1회 확인해 주세요.
- **백업 / 복구**: 원본은 `~/.epson-photoplus-patch-backup/`에 자동 저장되며, 메뉴의 **`3번`**으로 언제든 복구할 수 있습니다. (Epson 정식 서명까지 복구하려면 공식 설치 프로그램으로 재설치)

### 터미널 사용자용 명령어

```bash
./install.sh --stage1    # 1차 패치 (기본)
./install.sh --stage2    # 2차 패치 (선택)
./install.sh --rollback  # 원본으로 복구
```

## 라이선스

[MIT License](./LICENSE)
