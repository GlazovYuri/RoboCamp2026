from typing import Optional

from bridge.router.actions import Action, Actions


def Halt() -> list[Optional[Action]]:
    return [Actions.Stop()]*16


def Stop() -> list[Optional[Action]]:
    return [Actions.Stop()]*16
