#!/usr/bin/env python3
# -*-coding:utf8-*-
from typing import Optional

from .base_util import CanSystemInfoBase


class WindowsCanSystemInfo(CanSystemInfoBase):
    """Pass-through system info for Windows CAN interfaces.

    On Windows, CAN device presence is managed by USB/hardware drivers
    (WinUSB, PEAK, Kvaser, etc.) rather than kernel sysfs.  We let
    python-can surface connection errors at bus creation time instead
    of pre-checking.
    """

    @staticmethod
    def is_exists(channel: str) -> bool:
        return True

    @staticmethod
    def is_up(channel: str) -> bool:
        return True

    @staticmethod
    def get_bitrate(channel: str) -> Optional[int]:
        return None
