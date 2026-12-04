import os, tarfile, urllib.request, io

BRANCH = "latest-stable"
REPOS = ["main", "community"]
ARCHS = ["x86_64", "aarch64"]

# Wczytaj istniejace pakiety z katalogu packages/
existing = set()
if os.path.isdir("packages"):
    for d in os.listdir("packages"):
        base = d.replace("-arm64", "")
        existing.add(base)

# Dodatkowe popularne narzedzia CLI / Toybox / systemowe do automatycznego dodania
extra_tools = {
    "fastfetch", "htop", "btop", "jq", "ripgrep", "fd", "bat", "fzf", "tmux",
    "nano", "vim", "neovim", "tree", "ncdu", "curl", "wget", "git", "zip",
    "unzip", "p7zip", "tar", "rsync", "nmap", "iperf3", "tcpdump", "mtr",
    "python3", "nodejs", "lua5.4", "sqlite", "ffmpeg", "imagemagick", "less",
    "grep", "sed", "gawk", "findutils", "coreutils", "procps-ng", "pciutils", "usbutils"
}
target_pkgs = existing | extra_tools

for arch in ARCHS:
    catalog = {}
    for repo in REPOS:
        url = f"https://alpinelinux.org{BRANCH}/{repo}/{arch}/APKINDEX.tar.gz"
        try:
            data = urllib.request.urlopen(url, timeout=20).read()
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
                idx_txt = tf.extractfile("APKINDEX").read().decode("utf-8", errors="ignore")
                for block in idx_txt.strip().split("\n\n"):
                    meta = {}
                    for line in block.splitlines():
                        if len(line) > 2 and line[1] == ":":
                            meta[line[0]] = line[2:]
                    pkg_name = meta.get("P")
                    if pkg_name in target_pkgs and pkg_name not in catalog:
                        ver = meta.get("V", "1.0.0-r0")
                        desc = meta.get("T", f"{pkg_name} package").replace("\n", " ")
                        lic = meta.get("L", "MIT")
                        apk_url = f"https://alpinelinux.org{BRANCH}/{repo}/{arch}/{pkg_name}-{ver}.apk"
                        catalog[pkg_name] = (ver, lic, desc, apk_url)
        except Exception as e:
            print(f"Warn {arch}/{repo}: {e}")

    for pkg_name, (ver, lic, desc, apk_url) in catalog.items():
        folder = f"packages/{pkg_name}" if arch == "x86_64" else f"packages/{pkg_name}-arm64"
        os.makedirs(folder, exist_ok=True)
        # Zachowaj nazwe binarki, jesli w starym mur.pkg byla inna (np. ripgrep -> rg)
        bin_name = pkg_name
        pkg_file = os.path.join(folder, "mur.pkg")
        if os.path.exists(pkg_file):
            for l in open(pkg_file):
                if l.startswith("bin="):
                    bin_name = l.strip().split("=", 1)[1]
        with open(pkg_file, "w") as f:
            f.write(f"name={pkg_name}\nversion={ver}\narch={arch}\nlicense={lic}\n")
            f.write(f"description={desc}\nsource_archive={apk_url}\nbin={bin_name}\n")

print(f"Zaktualizowano automatycznie {len(target_pkgs)} pakietow!")
