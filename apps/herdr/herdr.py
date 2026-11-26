from talon import Context, Module, actions

mod = Module()
mod.apps.herdr = """
os: linux
and app.exe: herdr-app
os: linux
and app.name: herdr-app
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
@ctx.action_class("user")
class UserActions:
    def tab_jump(number: int):
        actions.key(f"ctrl-{number}")


@ctx.action_class("app")
class AppActions:
    def tab_open():
        actions.key("ctrl-shift-t")

    def tab_previous():
        actions.key("ctrl-pageup")

    def tab_next():
        actions.key("ctrl-pagedown")

    def tab_close():
        actions.key("ctrl-shift-w")


@ctx.action_class("edit")
class EditActions:
    def copy():
        actions.key("ctrl-shift-c")

    def paste():
        actions.key("ctrl-shift-v")

    def find(text: str = None):
        actions.key("ctrl-shift-f")
        if text:
            actions.insert(text)
