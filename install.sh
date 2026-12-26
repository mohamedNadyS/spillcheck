#!/usr/bin/env bash

set -e
# system="arch"
# if { ! command -v python >/dev/null 2>&1 && ! command -v python3 >/dev/null 2>&1; } || { ! command -v pipx >/dev/null 2>&1 && ! command -v python3-pipx >/dev/null 2>&1 && ! command -v python-pipx >/dev/null 2>&1; } ; then
#     if command -v pacman >/dev/null 2>&1; then
#         system="arch"
#         sudo pacman -S --needed --noconfirm python python-pipx
#     elif command -v dnf >/dev/null 2>&1; then
#         system="RHEL"
#         sudo dnf install -y python3 pipx
#     elif command -v zypper >/dev/null 2>&1; then
#         system="openSUSE"
#         sudo zypper install -y python3 python3-pipx
#     elif command -v apt-get >/dev/null 2>&1; then
#         system="ubnutu"
#         sudo apt-get update
#         sudo apt-get install -y python3 pipx
#     elif command -v brew >/dev/null 2>&1; then
#         system="mac"
#         brew install python pipx
#     else
#         echo "error unsupported package manager install the following dependencies manually: 
#         python3
#         pipx
#         then rerun this shell script"
#     fi
# fi

REPO="https://github.com/mohamedNadyS/spillcheck"

if ! command -v uv >/dev/null 2>&1; then
    echo "installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.local/bin:$PATH"
fi

echo "installing spillcheck..."
uv tool install --force "git+$REPO"
uv tool update-shell

echo "installed successfully, run restart the terminal or run ('source ~/.bashrc' / 'source ~/.zshrc' whatever your shell type is) so you can use spillcheck"