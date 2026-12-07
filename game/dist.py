import datetime, json, platform, shutil, subprocess, sys, sysconfig
from pathlib import Path

'''
BUILDS A PORTABLE RELEASE INTO game/dist

    python dist.py

Produces dist/CyberGame_<platform> (see build_name) with assets/
copied next to it, and a README.md of the guide's Setup chapter (see
write_readme). user_data/ is left out - the game creates it on
first run. PyInstaller can't cross-compile, so run this on each OS
you want a build for, from the venv that has PyInstaller installed.
'''

GAME_DIR = Path(__file__).resolve().parent
DIST_DIR = GAME_DIR / "dist"
NAME = "CyberGame"


def build_name() -> str:
    '''
    A PyInstaller build runs on the OS it was built on or newer, and only
    on the same CPU architecture. What "newer" is measured against
    differs per OS, so the name carries whatever actually limits where
    the build can run:
        Linux:   the glibc version (the distro itself doesn't matter)
        macOS:   the minimum macOS version this Python was built for
        Windows: nothing - builds run on any supported Windows version
    e.g. CyberGame_linux_glibc2.41_x86_64, CyberGame_windows_x86_64
    '''
    arch = platform.machine().lower()
    arch = {"amd64": "x86_64", "x64": "x86_64", "aarch64": "arm64"}.get(arch, arch)

    os_name = platform.system()
    if os_name == "Linux":
        libc, version = platform.libc_ver()
        tag = f"linux_{libc}{version}" if libc else "linux"
    elif os_name == "Darwin":
        target = sysconfig.get_config_var("MACOSX_DEPLOYMENT_TARGET") or platform.mac_ver()[0]
        tag = f"macos{target}"
    elif os_name == "Windows":
        tag = "windows"
    else:
        tag = os_name.lower()

    return f"{NAME}_{tag}_{arch}"


def write_build_info(path: Path):
    '''
    The commit and branch this build came from, for the footer (see
    src/app_core/version.py) - a build has no git checkout to ask.
    '''
    def git(*args: str) -> str | None:
        result = subprocess.run(["git", *args], cwd=GAME_DIR, capture_output=True, text=True)
        return result.stdout.strip() if result.returncode == 0 else None

    commit = git("rev-parse", "--short", "HEAD")
    if commit is not None and git("status", "--porcelain", "--untracked-files=no"):
        commit += "-dirty"
    info = {
        "commit": commit,
        "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
        "built": datetime.date.today().isoformat(),
    }
    path.write_text(json.dumps(info, indent=4) + "\n", encoding="utf-8")


def write_readme(path: Path):
    '''
    A README.md next to the executable - the first thing someone opens
    after unzipping - holding the guide's first chapter (Setup, see
    assets/guide/guide.json), its sections in order under one title.
    Each section's own title goes down a level to sit under that title.
    '''
    guide = GAME_DIR / "assets" / "guide"
    chapter = json.loads((guide / "guide.json").read_text(encoding="utf-8"))["chapters"][0]
    parts = [f"# Cyber-ICS Training Platform: {chapter['title']}",
             "The full guide is inside the app: press F1, or click the info symbol in the top-right corner."]
    for section in sorted((guide / chapter["folder"]).glob("*.md")):
        lines, fenced = [], False
        for line in section.read_text(encoding="utf-8").splitlines():
            if line.startswith("```"):
                fenced = not fenced
            lines.append("#" + line if not fenced and line.startswith("# ") else line)
        parts.append("\n".join(lines).strip())
    path.write_text("\n\n".join(parts) + "\n", encoding="utf-8")


def main():
    name = build_name()

    # Start from an empty dist/ so no stale builds or assets linger
    if DIST_DIR.exists():
        print(f"Clearing {DIST_DIR}")
        shutil.rmtree(DIST_DIR)

    # sys.executable -m PyInstaller uses this venv's PyInstaller even if
    # the `pyinstaller` command isn't on PATH
    # The executable's own icon, for Windows Explorer and shortcuts - the
    # window and taskbar icon is set at runtime from assets/icons/app.png.
    # Absolute, since PyInstaller resolves it from --specpath
    icon = ["--icon", str(GAME_DIR / "assets" / "icons" / "app.ico")] if platform.system() == "Windows" else []

    print("Running PyInstaller...")
    result = subprocess.run(
        [
            sys.executable, "-m", "PyInstaller",
            "--onefile",
            "--name", name,
            "--noconfirm",
            "--clean",
            "--specpath", "build",  # keep the generated .spec out of game/
            *icon,
            "main.py",
        ],
        cwd=GAME_DIR,
    )
    if result.returncode != 0:
        sys.exit(f"PyInstaller failed with exit code {result.returncode}.")

    print("Copying assets...")
    shutil.copytree(GAME_DIR / "assets", DIST_DIR / "assets")
    write_build_info(DIST_DIR / "assets" / "build.json")
    print("Writing README.md...")
    write_readme(DIST_DIR / "README.md")

    print(f"Done. Built {name} in {DIST_DIR}")


if __name__ == "__main__":
    main()
