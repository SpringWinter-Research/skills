"""Create an explicit public release archive. Does not publish or contact services."""
import sys
import gzip
import io
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FILES = [
    "LICENSE", "VERSION", "CHANGELOG.md", "validate.py", ".github/workflows/validate.yml", "README.md", "CONTRIBUTING.md", "SECURITY.md", "RELEASE.md", "LAUNCH.md", "package.py",
    ".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json",
    "plugins/springwinter/plugin.json",
    "plugins/springwinter/.claude-plugin/plugin.json",
    "plugins/springwinter/skills/springwinter/SKILL.md",
]
if len(sys.argv) != 2:
    raise SystemExit("Usage: python3 package.py /absolute/output.tgz")
output = Path(sys.argv[1]).resolve()
if output == ROOT or ROOT in output.parents:
    raise SystemExit("Write the archive outside the distribution directory")
with output.open("xb") as destination:
    with gzip.GzipFile(filename="", fileobj=destination, mode="wb", mtime=0) as compressed:
        with tarfile.open(fileobj=compressed, mode="w", format=tarfile.USTAR_FORMAT) as archive:
            for relative in sorted(FILES):
                source = ROOT / relative
                if any(path.is_symlink() for path in [source, *source.parents] if path != ROOT.parent and ROOT.parent in path.parents):
                    raise SystemExit(f"Symlink in release path: {relative}")
                if not source.is_file() or ROOT.resolve() not in source.resolve().parents:
                    raise SystemExit(f"Not a regular contained release file: {relative}")
                data = source.read_bytes()
                entry = tarfile.TarInfo(f"springwinter-skills/{relative}")
                entry.size, entry.mode, entry.mtime = len(data), 0o644, 0
                entry.uid = entry.gid = 0
                entry.uname = entry.gname = ""
                archive.addfile(entry, io.BytesIO(data))
print(output)
