#!/usr/bin/env bash
# cron no_agent 包装：显式用 python3.11（系统 python3=3.6.8 不支持 capture_output）
exec /usr/bin/python3.11 /home/admin/wuhoo-workspace/docs/gushi-chuanyue-video/retry_pan_archive.py
