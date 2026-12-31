#!/usr/bin/env bash
set -e
mkdir -p ~/.config/systemd/user
cp systemd/voltflow.service ~/.config/systemd/user/voltflow.service
systemctl --user daemon-reload
systemctl --user enable --now voltflow.service
echo "VoltFlow kuruldu ve baslatildi."
