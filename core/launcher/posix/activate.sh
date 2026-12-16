# ARVILO session activation for Linux and macOS (Bash/Zsh).
# Source this file to expose the project-local command in this shell only.
# It does not edit shell profiles, system PATH, or files outside the project.
if [ -n "${ZSH_VERSION:-}" ]; then
  # Keep Zsh-only prompt expansion inside eval so POSIX parsers can read this file.
  _ARVILO_ACTIVATE_SOURCE=$(eval 'printf "%s" "${(%):-%x}"')
elif [ -n "${BASH_VERSION:-}" ]; then
  _ARVILO_ACTIVATE_SOURCE=${BASH_SOURCE[0]}
else
  printf '%s\n' 'ARVILO activation supports Bash and Zsh. Source this file from one of those shells.' >&2
  return 1 2>/dev/null || exit 1
fi
_ARVILO_LAUNCHER_DIR=$(CDPATH= cd -P "$(dirname "$_ARVILO_ACTIVATE_SOURCE")" && pwd)
case ":$PATH:" in
  *":$_ARVILO_LAUNCHER_DIR:"*) ;;
  *) PATH="$_ARVILO_LAUNCHER_DIR:$PATH" ;;
esac
export PATH
unset _ARVILO_ACTIVATE_SOURCE _ARVILO_LAUNCHER_DIR
