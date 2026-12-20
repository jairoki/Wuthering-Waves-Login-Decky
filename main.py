import asyncio
import os
from pathlib import Path
import re
import subprocess
import time
import decky

TOOLS = ("xdotool", "xwininfo", "xprop", "pgrep")
WINDOW = re.compile(r'(?m)^     (0x[\da-f]+) .*"steam_app_3513350"\)  (\d+)x(\d+)\+(-?\d+)\+(-?\d+)')

def run(*args, display=None):
    env = dict(os.environ, LC_ALL="C")
    env.pop("LD_LIBRARY_PATH", None)
    if display:
        env["DISPLAY"] = display
    p = subprocess.run(["/usr/bin/" + args[0], *args[1:]], env=env,
                       timeout=2, capture_output=True, text=True, errors="replace")
    if p.returncode and not (args[0] == "pgrep" and p.returncode == 1):
        raise OSError(args[0])
    return p.stdout

def scan(call):
    windows = {m[1]:tuple(map(int,m.groups()[1:]))
               for m in WINDOW.finditer(call("xwininfo","-root","-tree"))}
    width,height = map(int,call("xdotool","getdisplaygeometry").split())
    def parent(win):
        props = call("xprop","-id",win,"WM_TRANSIENT_FOR","_NET_WM_WINDOW_TYPE")
        match = re.search(r"window id # (0x[\da-f]+)",props)
        if match and "_NET_WM_WINDOW_TYPE_DIALOG" in props and "IsViewable" in call("xwininfo","-id",win):
            return match[1]
    for win,(w,h,x,y) in windows.items():
        if not (250 < w < width and 150 < h <= height):
            continue
        cx,cy = (width-w)//2,(height-h)//2
        bg = parent(win)
        if windows.get(bg) not in ((width,height,0,0),(width,height,width+10,0)):
            continue
        if windows.get(parent(bg)) != (width,height,0,0):
            continue
        if windows[bg][2] and (x,y)==(cx,cy):
            return "centered"
        if (x,y)!=(cx,cy):
            call("xdotool","windowmove",win,str(cx),str(cy))
        call("xdotool","windowraise",win)
        call("xdotool","windowmove",bg,str(width+10),"0")
        return "adjusted"
    return "waiting"

def check():
    if any(not os.access("/usr/bin/"+t,os.X_OK) for t in TOOLS):
        return "missing"
    if run("pgrep","-f",r"^/usr/bin/python3 /[^ ]*/\.local/bin/wuwa-dialog\.py$").strip():
        return "legacy"
    for pid in run("pgrep","-x","Client-Win64-Sh").split():
        try:
            env = Path("/proc",pid,"environ").read_bytes().split(b"\0")
        except FileNotFoundError:
            continue
        if b"SteamAppId=3513350" not in env:
            continue
        display = next((v[8:].decode() for v in env if v.startswith(b"DISPLAY=")),"")
        if not re.fullmatch(r":\d+(?:\.\d+)?",display):
            return "display"
        return scan(lambda *args:run(*args,display=display))
    return "idle"

class Plugin:
    state = "idle"
    count = 0
    enabled = True
    worker = None

    async def _main(self):
        self.flag = Path(decky.DECKY_PLUGIN_SETTINGS_DIR)/"disabled"
        self.enabled = not self.flag.exists()
        self.lock = asyncio.Lock()
        self.worker = asyncio.create_task(self._watch())

    async def _watch(self):
        while True:
            async with self.lock:
                if self.enabled:
                    try:
                        self.state = await asyncio.to_thread(check)
                        if self.state == "adjusted":
                            self.count += 1
                    except Exception as exc:
                        if self.state != "error":
                            decky.logger.warning("Window check failed: %s",type(exc).__name__)
                        self.state = "error"
            await asyncio.sleep(1.5 if self.state in ("waiting","adjusted","centered") else 5)

    async def status(self):
        return dict(enabled=self.enabled,state=self.state,count=self.count)

    async def set_enabled(self, value):
        async with self.lock:
            if value:
                self.flag.unlink(missing_ok=True)
            else:
                self.flag.parent.mkdir(parents=True,exist_ok=True)
                self.flag.touch()
            self.enabled = bool(value)
            self.state = "idle" if value else "off"
        return await self.status()

    async def _unload(self):
        if self.worker:
            self.worker.cancel()
            await asyncio.gather(self.worker,return_exceptions=True)
