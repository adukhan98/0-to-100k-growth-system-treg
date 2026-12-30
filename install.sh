#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$SCRIPT_DIR/skills"
INSTALLED_ANY=0

install_to() {
  local target_dir="$1"
  local label="$2"
  mkdir -p "$target_dir"
  for s in growth-system niche-interviewer unique-positioning-builder bullseye-builder topic-scanner format-finder six-by-five-builder; do
    rm -rf "$target_dir/$s"
    cp -R "$SKILLS_SRC/$s" "$target_dir/$s"
  done
  chmod +x "$target_dir/growth-system/scripts/treg_growth.py"
  echo "Installed all 7 skills to $label ($target_dir)"
  INSTALLED_ANY=1
}

if [ -d "$HOME/.gemini" ]; then
  install_to "$HOME/.gemini/config/skills" "Antigravity / Gemini"
fi

if [ -d "$HOME/.claude" ]; then
  install_to "$HOME/.claude/skills" "Claude Code"
fi

if [ "$INSTALLED_ANY" -eq 0 ]; then
  install_to "$HOME/.gemini/config/skills" "Default (~/.gemini/config/skills)"
fi

echo ""
echo "Checking treg CLI..."
if command -v treg >/dev/null 2>&1; then
  python3 "$SKILLS_SRC/growth-system/scripts/treg_growth.py" preflight || true
else
  echo "treg is not installed yet."
  echo "Install + sign in with:"
  echo "  curl -fsSL https://treg.to/install.sh | sh && treg login"
  echo "Then check balance / add credit (\$5 lasts months):"
  echo "  treg balance && treg topup"
fi
