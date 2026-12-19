#!/bin/bash
set -euo pipefail

bind_address="${APO_BIND_ADDRESS:-127.0.0.1}"
vnc_password="${APO_VNC_PASSWORD:-}"
unset APO_VNC_PASSWORD

runtime_dir="$(mktemp -d)"
export XDG_RUNTIME_DIR="$runtime_dir"
children=()

stop_processes() {
    if (( ${#children[@]} )); then
        kill "${children[@]}" 2>/dev/null || true
        wait "${children[@]}" 2>/dev/null || true
    fi
    rm -f -- "$runtime_dir/vnc.pass"
    rmdir -- "$runtime_dir" 2>/dev/null || true
}

trap stop_processes EXIT
trap 'exit 143' TERM
trap 'exit 130' INT

vnc_security=(-SecurityTypes None)
if [[ -n "$vnc_password" ]]; then
    if [[ ! "$vnc_password" =~ ^[A-Za-z0-9]{8}$ ]]; then
        echo "APO_VNC_PASSWORD must contain eight letters or digits." >&2
        exit 1
    fi
    (umask 077; printf '%s\n' "$vnc_password" | tigervncpasswd -f > "$runtime_dir/vnc.pass")
    vnc_security=(-SecurityTypes VncAuth -PasswordFile "$runtime_dir/vnc.pass")
elif [[ "$bind_address" != "127.0.0.1" ]]; then
    echo "Set APO_VNC_PASSWORD before publishing APO Studio on the local network." >&2
    exit 1
fi
unset vnc_password

Xtigervnc "$DISPLAY" -geometry 1366x850 -depth 24 -localhost yes -rfbport 5900 \
    -nolisten tcp -ac -desktop "APO Studio" "${vnc_security[@]}" &
vnc_pid=$!
children+=("$vnc_pid")

for (( attempt=0; attempt<100; attempt++ )); do
    if xdpyinfo >/dev/null 2>&1; then
        break
    fi
    if ! kill -0 "$vnc_pid" 2>/dev/null; then
        echo "The APO Studio X server stopped during startup." >&2
        exit 1
    fi
    sleep 0.1
done
if ! xdpyinfo >/dev/null 2>&1; then
    echo "The APO Studio X server did not start." >&2
    exit 1
fi

openbox --sm-disable &
children+=("$!")
websockify --web /usr/share/novnc 6080 127.0.0.1:5900 &
children+=("$!")
/opt/apo/.venv/bin/apo &
children+=("$!")

wait -n "${children[@]}"
