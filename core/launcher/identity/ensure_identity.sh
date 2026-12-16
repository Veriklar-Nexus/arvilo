#!/bin/sh
# Validate cached ARVILO project and host identity; repair only identity records if stale.
set -eu

if [ "$#" -lt 1 ] || [ -z "${1:-}" ]; then
  printf '%s\n' 'ARVILO identity validation requires a project root.' >&2
  exit 2
fi

PROJECT_ROOT=$1
PROJECT_ROOT=$(CDPATH= cd -P "$PROJECT_ROOT" && pwd -P)

ENCODING_HELPER="$PROJECT_ROOT/core/launcher/posix/encoding.sh"
[ -f "$ENCODING_HELPER" ] || {
  printf '%s\n' 'ARVILO identity components are incomplete: POSIX encoding helper is missing.' >&2
  exit 2
}
. "$ENCODING_HELPER"

REGISTRATION_DIR="$PROJECT_ROOT/data/registration"
SYSTEM_INFO="$REGISTRATION_DIR/system_info.json"
PROJECT_REGISTRATION="$REGISTRATION_DIR/registration.json"
SETUP_SCRIPT="$PROJECT_ROOT/core/control_center/system/setup/setup.sh"
VALIDATORS="$PROJECT_ROOT/core/control_center/system/validation/validators.sh"

[ -f "$SETUP_SCRIPT" ] && [ -f "$VALIDATORS" ] || {
  printf '%s\n' 'ARVILO project identity components are incomplete.' >&2
  exit 2
}

. "$VALIDATORS"

case "$(uname -s)" in
  Linux) CURRENT_OS=linux ;;
  Darwin) CURRENT_OS=macos ;;
  *)
    printf '%s\n' 'This platform requires its native ARVILO launcher.' >&2
    exit 2
    ;;
esac

case "$(uname -m)" in
  x86_64|amd64|x64) CURRENT_ARCH=x86_64 ;;
  aarch64|arm64) CURRENT_ARCH=arm64 ;;
  *)
    printf '%s\n' 'Unsupported system architecture.' >&2
    exit 2
    ;;
esac

case "$CURRENT_OS" in
  macos) CURRENT_OS_VERSION=$(sw_vers -productVersion 2>/dev/null || uname -r) ;;
  linux) CURRENT_OS_VERSION=$(uname -r) ;;
esac

CURRENT_EXECUTION_ENVIRONMENT=native
if [ "$CURRENT_OS" = linux ] && {
  [ -n "${WSL_INTEROP:-}" ] ||
  grep -qiE 'microsoft|wsl' /proc/version 2>/dev/null
}; then
  CURRENT_EXECUTION_ENVIRONMENT=wsl
fi

identity_valid() {
  qv_validate_system_info "$SYSTEM_INFO" "$CURRENT_OS" "$CURRENT_ARCH" "$CURRENT_OS_VERSION" "$CURRENT_EXECUTION_ENVIRONMENT" &&
    qv_validate_project_registration "$PROJECT_REGISTRATION" "$PROJECT_ROOT"
}

if identity_valid; then
  exit 0
fi

# Reuse the authoritative Setup implementation in identity-only mode.
# This does not register a global command or change shell profiles/PATH settings.
sh "$SETUP_SCRIPT" --identity-only

identity_valid || {
  printf '%s\n' 'ARVILO could not verify this project identity after registration.' >&2
  exit 2
}

exit 0
