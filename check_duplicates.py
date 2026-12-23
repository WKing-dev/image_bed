"""仅报告内容完全相同的图片，保留所有引用路径。"""
from collections import defaultdict
from filecmp import cmp
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".bmp", ".ico"}


def scan():
    by_size = defaultdict(list)
    count = 0
    for path in sorted(ROOT.rglob("*")):
        if ".git" in path.parts or path.suffix.lower() not in EXTENSIONS:
            continue
        if path.is_symlink() or not path.is_file():
            continue
        count += 1
        groups = by_size[path.stat().st_size]
        for group in groups:
            if cmp(path, group[0], shallow=False):
                group.append(path)
                break
        else:
            groups.append([path])

    duplicates = [g for groups in by_size.values() for g in groups if len(g) > 1]
    print(f"图片 {count} 张，重复 {len(duplicates)} 组")
    for i, group in enumerate(duplicates, 1):
        print(f"第 {i} 组：")
        for path in group:
            print("  " + path.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    scan()
