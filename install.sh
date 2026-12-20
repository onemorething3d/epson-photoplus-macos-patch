#!/usr/bin/env bash
set -euo pipefail

APP="/Applications/Epson Software/Epson Photo+.app"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
MODE="stage1"
BACKUP_DIR="${HOME}/.epson-photoplus-patch-backup"

for arg in "$@"; do
  case "$arg" in
    --stage1) MODE="stage1" ;;
    --stage2) MODE="stage2" ;;
    --rollback) MODE="rollback" ;;
    --help|-h)
      echo "Usage: ./install.sh [--stage1 | --stage2 | --rollback]"
      echo "  --stage1   (기본) 네트워크 10초 제한 + 시작 체크 3종 우회"
      echo "  --stage2   1차 + preparePrinter 스킵 (추가 단축, 선택 옵션)"
      echo "  --rollback 원본 백업본으로 복구"
      exit 0
      ;;
    *)
      echo "Unknown option: $arg"
      exit 1
      ;;
  esac
done

if pgrep -f "Epson Photo\.app/Contents/MacOS|Epson Photo\+\.app/Contents/MacOS" >/dev/null 2>&1; then
  echo "[ERROR] Epson Photo+가 실행 중입니다. 먼저 종료(Cmd+Q)한 뒤 다시 실행해 주세요."
  exit 1
fi

case "$MODE" in
  stage1)
    echo "==> 1차 패치 적용 중 (네트워크 타임아웃/우회)..."
    sudo python3 "$SCRIPT_DIR/patch.py" --app "$APP" --backup-dir "$BACKUP_DIR" --stage 1
    ;;
  stage2)
    echo "==> 2차 패치 적용 중 (1차 + preparePrinter 스킵)..."
    sudo python3 "$SCRIPT_DIR/patch.py" --app "$APP" --backup-dir "$BACKUP_DIR" --stage 2
    ;;
  rollback)
    echo "==> 원본 백업본으로 롤백 중..."
    sudo python3 "$SCRIPT_DIR/patch.py" --app "$APP" --backup-dir "$BACKUP_DIR" --rollback
    ;;
esac

echo "==> Ad-hoc 재서명 및 격리 속성 제거..."
sudo codesign --force --deep --sign - --preserve-metadata=entitlements,flags "$APP"
sudo xattr -dr com.apple.quarantine "$APP"

echo "==> 서명 검증..."
codesign --verify --deep --strict -v "$APP"
codesign -d --entitlements - "$APP" 2>&1 | grep -q "com.apple.security.cs.disable-library-validation" \
  && echo "[OK] disable-library-validation 엔타이틀먼트 유지 확인" \
  || echo "[WARN] disable-library-validation 엔타이틀먼트를 확인하세요"

echo "==> 완료!"
