#!/usr/bin/env bash
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

clear
echo "=============================================="
echo "  Epson Photo+ 4.0.4.0 시작 속도 개선 패치"
echo "=============================================="
echo ""
echo "  1) 1차 패치 적용 (권장, 기본)"
echo "     - 서버 대기 시간 단축 (1분+ → 약 21초)"
echo ""
echo "  2) 2차 패치 적용 (1차 확인 후 선택)"
echo "     - 프린터 초기화 대기 생략 (약 21초 → 약 5.6초)"
echo ""
echo "  3) 원본으로 복구 (롤백)"
echo ""
echo "  0) 종료"
echo ""
read -r -p "원하는 번호를 입력하고 Enter를 누르세요 [1]: " CHOICE
CHOICE="${CHOICE:-1}"

case "$CHOICE" in
  1) FLAG="--stage1" ;;
  2) FLAG="--stage2" ;;
  3) FLAG="--rollback" ;;
  0)
    echo "종료합니다."
    exit 0
    ;;
  *)
    echo "잘못된 입력입니다. 종료합니다."
    read -r -p "Enter를 눌러 창을 닫으세요..." _
    exit 1
    ;;
esac

echo ""
echo "※ 맥 로그인 비밀번호를 물어보면 입력하고 Enter를 누르세요."
echo "   (보안상 입력하는 글자나 * 표시가 안 보이는 게 정상입니다.)"
echo ""

bash "$SCRIPT_DIR/install.sh" "$FLAG"
STATUS=$?

echo ""
if [ "$STATUS" -eq 0 ]; then
  echo "✅ 작업이 완료되었습니다. 이제 Epson Photo+를 실행해 보세요!"
else
  echo "❌ 작업 중 오류가 발생했습니다 (종료 코드: $STATUS)."
  echo "   위 메시지를 캡처해 보내주시면 확인해 드리겠습니다."
fi
echo ""
read -r -p "Enter를 눌러 창을 닫으세요..." _
