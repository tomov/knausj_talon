from talon import Context, Module, actions

mod = Module()
mod.apps.herdr = """
os: linux
and app.exe: herdr-app
os: linux
and app.name: herdr-app
os: mac
and app.bundle: dev.herdr.app
"""

ctx = Context()
ctx.matches = r"""
app: herdr
"""
ctx.tags = [
    "terminal",
    "user.tabs",
    "user.generic_unix_shell",
    "user.git",
    "user.kubectl",
]

# default herdr keys, see ~/.config/herdr-app/keys.json
# on mac, talon's default tab/copy/paste/find keys (cmd-t, cmd-w, cmd-shift-[ ],
# cmd-c, cmd-v, cmd-f) already match herdr's, so only tab_jump is overridden
ctx_linux = Context()
ctx_linux.matches = r"""
os: linux
app: herdr
"""

ctx_mac = Context()
ctx_mac.matches = r"""
os: mac
app: herdr
"""


@ctx_mac.action_class("user")
class MacUserActions:
    def tab_jump(number: int):
        actions.key(f"cmd-{number}")


@ctx_linux.action_class("user")
class LinuxUserActions:
    def tab_jump(number: int):
        actions.key(f"ctrl-{number}")


@ctx_linux.action_class("app")
class LinuxAppActions:
    def tab_open():
        actions.key("ctrl-shift-t")

    def tab_previous():
        actions.key("ctrl-pageup")

    def tab_next():
        actions.key("ctrl-pagedown")

    def tab_close():
        actions.key("ctrl-shift-w")


@ctx_linux.action_class("edit")
class LinuxEditActions:
    def copy():
        actions.key("ctrl-shift-c")

    def paste():
        actions.key("ctrl-shift-v")

    def find(text: str = None):
        actions.key("ctrl-shift-f")
        if text:
            actions.insert(text)
