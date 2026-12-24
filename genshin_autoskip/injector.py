"""Virtual uinput keyboard — kernel-level input, indistinguishable from real hardware to Wine."""
import time

from evdev import UInput, ecodes as e


class VirtualKeyboard:
    def __init__(self) -> None:
        self._ui = UInput({e.EV_KEY: [e.KEY_F, e.KEY_ESC]}, name="genshin-autoskip-kbd")

    def press(self, keycode: int = e.KEY_F, hold: float = 0.03) -> None:
        self._ui.write(e.EV_KEY, keycode, 1)
        self._ui.syn()
        if hold > 0:
            time.sleep(hold)
        self._ui.write(e.EV_KEY, keycode, 0)
        self._ui.syn()

    def close(self) -> None:
        self._ui.close()
