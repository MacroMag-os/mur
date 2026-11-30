import json
import os
import shutil

os.makedirs("packages", exist_ok=True)

if os.path.exists("packages/riverdale"):
    shutil.rmtree("packages/riverdale")

packages = [
    ("fastfetch", "2.31.0", "x86_64", "MIT", "Maintained, feature-rich and performance oriented system information tool", "source_archive", "https://dl-cdn.alpinelinux.org/alpine/v3.21/community/x86_64/fastfetch-2.31.0-r0.apk", "fastfetch"),
    ("nano", "7.2", "x86_64", "GPL-3.0", "Terminal text editor written in C", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/x86_64/nano", "nano"),
    ("nano-arm64", "7.2", "arm64", "GPL-3.0", "Terminal text editor written in C (ARM64)", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/aarch64/nano", "nano"),
    ("ncdu", "1.19", "x86_64", "MIT", "NCurses disk usage analyzer written in C", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/x86_64/ncdu", "ncdu"),
    ("ncdu-arm64", "1.19", "arm64", "MIT", "NCurses disk usage analyzer written in C (ARM64)", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/aarch64/ncdu", "ncdu"),
    ("ripgrep", "14.1.1", "x86_64", "MIT", "Fast line-oriented search tool written in Rust", "url", "https://github.com/borestad/static-binaries/raw/main/x86_64/rg", "rg"),
    ("curl-arm64", "8.21.0", "arm64", "MIT", "Command-line tool for transferring data with URLs (ARM64)", "url", "https://github.com/moparisthebest/static-curl/releases/latest/download/curl-aarch64", "curl"),
    ("htop-arm64", "3.3.0", "arm64", "GPL-2.0", "Interactive text-mode process viewer and system monitor (ARM64)", "url", "https://github.com/borestad/static-binaries/raw/main/aarch64/htop", "htop"),
    ("tmux-arm64", "3.4", "arm64", "ISC", "Terminal multiplexer for managing multiple shell sessions (ARM64)", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/aarch64/tmux", "tmux"),
    ("rsync-arm64", "3.3.0", "arm64", "GPL-3.0", "Fast incremental file transfer and synchronization utility (ARM64)", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/aarch64/rsync", "rsync"),
    ("zstd-arm64", "1.5.6", "arm64", "BSD-3-Clause", "Fast lossless compression algorithm targeting real-time scenarios (ARM64)", "url", "https://github.com/borestad/static-binaries/raw/main/aarch64/zstd", "zstd"),
    ("xz-arm64", "5.6.2", "arm64", "0BSD", "General-purpose data compression utility with high compression ratio (ARM64)", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/aarch64/xz", "xz"),
    ("less-arm64", "643", "arm64", "GPL-3.0", "Terminal pager program for viewing text files screen by screen (ARM64)", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/aarch64/less", "less"),
    ("make-arm64", "4.4.1", "arm64", "GPL-3.0", "GNU Make build automation tool for compiling projects (ARM64)", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/aarch64/make", "make"),
    ("strace-arm64", "6.10", "arm64", "LGPL-2.1", "Diagnostic and debugging userspace tracer for Linux syscalls (ARM64)", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/aarch64/strace", "strace"),
    ("socat-arm64", "1.8.0.0", "arm64", "GPL-2.0", "Multipurpose relay for bidirectional data transfer between channels (ARM64)", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/aarch64/socat", "socat"),
    ("bsdtar-arm64", "3.7.4", "arm64", "BSD-2-Clause", "Multi-format archive and compression utility (ARM64)", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/aarch64/bsdtar", "bsdtar"),
    ("nc-arm64", "1.10", "arm64", "BSD-3-Clause", "TCP/IP swiss army knife for network connections (ARM64)", "url", "https://github.com/ryanwoodsmall/static-binaries/raw/master/aarch64/nc", "nc")
]

for folder, version, arch, lic, desc, url_key, link, binary in packages:
    pkg_name = folder[:-6] if folder.endswith("-arm64") else folder
    pkg_dir = os.path.join("packages", folder)
    os.makedirs(pkg_dir, exist_ok=True)
    content = (
        f"name={pkg_name}\n"
        f"version={version}\n"
        f"arch={arch}\n"
        f"license={lic}\n"
        f"description={desc}\n"
        f"{url_key}={link}\n"
        f"bin={binary}\n"
    )
    with open(os.path.join(pkg_dir, "mur.pkg"), "w", encoding="utf-8") as f:
        f.write(content)

index_entries = []
for root, dirs, files in os.walk("packages"):
    dirs.sort()
    for fname in sorted(files):
        if fname.endswith(".pkg"):
            entry = {}
            with open(os.path.join(root, fname), "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if "=" in line and not line.startswith("#"):
                        k, v = line.split("=", 1)
                        entry[k.strip()] = v.strip()
            if "name" in entry:
                index_entries.append(entry)

with open("index.json", "w", encoding="utf-8") as f:
    json.dump(index_entries, f, indent=2)

print(f"Updated {len(index_entries)} packages in index.json successfully.")
