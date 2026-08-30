#!/usr/bin/env python3
"""
vibe-skills CLI — Universal Vibe Coding Skill Platform.

Commands:
  discover, search, list, inspect, import, normalize, fuse, scan, test,
  benchmark, update, doctor, export, install, uninstall, publish,
  quarantine, approve
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry"
CONFIG = ROOT / "config"


def _load_json(path: Path):
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def _load_skills():
    data = _load_json(REGISTRY / "skills.json")
    return (data or {}).get("skills", [])


def cmd_doctor(args):
    """Verify platform health."""
    print("Vibe Skills Doctor")
    print("=" * 40)
    skills = _load_skills()
    providers = _load_json(REGISTRY / "providers.json")
    models = _load_json(REGISTRY / "models.json")
    print(f"  skills loaded:    {len(skills)}")
    print(f"  providers loaded: {len((providers or {}).get('providers', []))}")
    print(f"  models loaded:    {len((models or {}).get('models', []))}")
    print(f"  config present:   {CONFIG.exists()}")
    print(f"  registry present: {REGISTRY.exists()}")
    quarantined = [s for s in skills if s.get("security_status") == "quarantined"]
    print(f"  quarantined:      {len(quarantined)}")
    if quarantined:
        for q in quarantined:
            print(f"    - {q['name']}")
    print("=" * 40)
    print("OK" if not quarantined else "WARN: quarantined skills present")
    return 0 if not quarantined else 1


def cmd_list(args):
    skills = _load_skills()
    if args.provider:
        skills = [s for s in skills if args.provider in s.get("tags", [])]
    if args.category:
        skills = [s for s in skills if s["category"] == args.category]
    if args.status:
        skills = [s for s in skills if s["status"] == args.status]
    for s in skills:
        print(f"{s['name']:40s}  {s['version']:8s}  {s['category']:24s}  {s['security_status']}")


def cmd_search(args):
    q = args.query.lower()
    skills = _load_skills()
    matches = []
    for s in skills:
        haystack = " ".join([
            s["name"], s["description"], s["category"], s["domain"],
            " ".join(s["tags"]), " ".join(s["triggers"]),
            " ".join(s["capabilities"]),
        ]).lower()
        if q in haystack:
            matches.append(s)
    if not matches:
        print(f"No skills matched '{args.query}'.")
        return 1
    for s in matches:
        print(f"{s['name']:40s}  {s['description']}")
    return 0


def cmd_inspect(args):
    skills = _load_skills()
    for s in skills:
        if s["name"] == args.skill:
            print(json.dumps(s, indent=2))
            return 0
    # try path-based lookup
    for s in skills:
        if args.skill in s["path"]:
            print(json.dumps(s, indent=2))
            return 0
    print(f"Skill '{args.skill}' not found.", file=sys.stderr)
    return 1


def cmd_export(args):
    skills = _load_skills()
    if args.format == "json":
        out = {"version": "1.0.0", "skills": skills}
        Path(args.output).write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    elif args.format == "md":
        lines = ["# Skill Export", ""]
        for s in skills:
            lines.append(f"## {s['name']}")
            lines.append("")
            lines.append(f"- **Version**: {s['version']}")
            lines.append(f"- **Category**: {s['category']}")
            lines.append(f"- **Description**: {s['description']}")
            lines.append(f"- **License**: {s['license']}")
            lines.append(f"- **Security**: {s['security_status']}")
            lines.append("")
        Path(args.output).write_text("\n".join(lines), encoding="utf-8")
    else:
        print(f"Unknown format: {args.format}", file=sys.stderr)
        return 1
    print(f"Exported {len(skills)} skills to {args.output}")
    return 0


def cmd_scan(args):
    skills = _load_skills()
    for s in skills:
        if s["name"] == args.skill:
            print(f"[scan] {s['name']}")
            print(f"  security_status: {s['security_status']}")
            print(f"  license:         {s['license']}")
            print(f"  status:          {s['status']}")
            print("  (full pipeline requires engine integration)")
            return 0
    print(f"Skill '{args.skill}' not found.", file=sys.stderr)
    return 1


def cmd_fuse(args):
    print(f"[fuse] family={args.family}")
    print("  (fusion engine integration required to produce Universal Skill)")
    return 0


def cmd_benchmark(args):
    print(f"[benchmark] skill={args.skill}")
    print("  (benchmark engine integration required to run suite)")
    return 0


def cmd_discover(args):
    providers = _load_json(REGISTRY / "providers.json")
    prov_list = (providers or {}).get("providers", [])
    if args.provider:
        prov_list = [p for p in prov_list if p["name"] == args.provider]
    for p in prov_list:
        print(f"[discover] {p['name']:14s}  posture={p['license_posture']:24s}  status={p['status']}")
    return 0


def cmd_import(args):
    print(f"[import] source={args.source}")
    print("  (importer integration required to clone/parse/normalize/scan)")
    return 0


def cmd_normalize(args):
    print(f"[normalize] skill={args.skill}")
    return 0


def cmd_test(args):
    print(f"[test] skill={args.skill}")
    return 0


def cmd_update(args):
    print(f"[update] provider={args.provider or 'all'}")
    return 0


def _resolve_skill(query: str):
    skills = _load_skills()
    q = query.strip().lower()
    for s in skills:
        if s["name"].lower() == q:
            return s
    for s in skills:
        cat_name = f"{s['category']}/{s['name']}".lower()
        if q == cat_name or q == s["path"].lower() or q in s["path"].lower():
            return s
    return None


def cmd_install(args):
    skill = _resolve_skill(args.skill)
    if not skill:
        print(f"Error: Skill '{args.skill}' not found in registry.", file=sys.stderr)
        return 1

    src_dir = ROOT / skill["path"]
    if not src_dir.exists():
        print(f"Error: Skill source directory '{src_dir}' does not exist.", file=sys.stderr)
        return 1

    target = Path(args.target).resolve()
    target.mkdir(parents=True, exist_ok=True)

    if target.name == skill["name"]:
        dest_dir = target
    elif target.name in ("skills", ".agents", "agents", ".claude"):
        if target.name in (".agents", "agents"):
            dest_dir = target / "skills" / skill["name"]
        else:
            dest_dir = target / skill["name"]
    elif (target / ".agents" / "skills").exists():
        dest_dir = target / ".agents" / "skills" / skill["name"]
    elif (target / ".claude" / "skills").exists():
        dest_dir = target / ".claude" / "skills" / skill["name"]
    else:
        dest_dir = target / ".agents" / "skills" / skill["name"]

    dest_dir.parent.mkdir(parents=True, exist_ok=True)

    if getattr(args, "symlink", False):
        if dest_dir.is_symlink() or dest_dir.exists():
            if dest_dir.is_symlink():
                dest_dir.unlink()
            else:
                shutil.rmtree(dest_dir)
        dest_dir.symlink_to(src_dir, target_is_directory=True)
        print(f"[install] Symlinked {skill['name']} -> {dest_dir}")
    else:
        shutil.copytree(src_dir, dest_dir, dirs_exist_ok=True)
        print(f"[install] Installed {skill['name']} -> {dest_dir}")

    return 0


def cmd_uninstall(args):
    skill_name = args.skill.split("/")[-1]
    target = Path(args.target).resolve()

    candidates = [
        target / ".agents" / "skills" / skill_name,
        target / ".claude" / "skills" / skill_name,
        target / "skills" / skill_name,
        target / skill_name,
        target if target.name == skill_name else None,
    ]
    removed = False
    for cand in candidates:
        if cand and cand.exists():
            if cand.is_symlink():
                cand.unlink()
            elif cand.is_dir():
                shutil.rmtree(cand)
            elif cand.is_file():
                cand.unlink()
            print(f"[uninstall] Removed {skill_name} from {cand}")
            removed = True
            break

    if not removed:
        print(f"Warning: Skill '{skill_name}' not found under target '{args.target}'.", file=sys.stderr)
        return 1
    return 0


def cmd_publish(args):
    print(f"[publish] skill={args.skill}")
    return 0


def cmd_quarantine(args):
    print(f"[quarantine] skill={args.skill} reason={args.reason}")
    return 0


def cmd_approve(args):
    print(f"[approve] skill={args.skill} reason={args.reason}")
    return 0


def cmd_detect(args):
    try:
        from cli import auto_detect
    except ImportError:
        import auto_detect
    
    target_dir = args.target if getattr(args, "target", None) else "."
    registry_path = REGISTRY / "skills.json"
    auto_detect.main(target_dir, str(registry_path))
    return 0


def build_parser():
    p = argparse.ArgumentParser(prog="vibe-skills",
                                description="Universal Vibe Coding Skill Platform CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("detect", help="Auto-detect active skills for the workspace project")
    sp.add_argument("--target", default=".", help="Target project directory to analyze")
    sp.set_defaults(func=cmd_detect)

    sub.add_parser("doctor", help="Verify platform health").set_defaults(func=cmd_doctor)

    sp = sub.add_parser("list", help="List all skills")
    sp.add_argument("--provider")
    sp.add_argument("--category")
    sp.add_argument("--status")
    sp.set_defaults(func=cmd_list)

    sp = sub.add_parser("search", help="Search skills")
    sp.add_argument("query")
    sp.set_defaults(func=cmd_search)

    sp = sub.add_parser("inspect", help="Inspect a skill")
    sp.add_argument("skill")
    sp.set_defaults(func=cmd_inspect)

    sp = sub.add_parser("import", help="Import a skill")
    sp.add_argument("source")
    sp.set_defaults(func=cmd_import)

    sp = sub.add_parser("normalize", help="Normalize a staged skill")
    sp.add_argument("skill")
    sp.set_defaults(func=cmd_normalize)

    sp = sub.add_parser("fuse", help="Fuse a skill family")
    sp.add_argument("family")
    sp.set_defaults(func=cmd_fuse)

    sp = sub.add_parser("scan", help="Run the security pipeline")
    sp.add_argument("skill")
    sp.set_defaults(func=cmd_scan)

    sp = sub.add_parser("test", help="Run regression tests")
    sp.add_argument("skill")
    sp.add_argument("--regression", action="store_true")
    sp.set_defaults(func=cmd_test)

    sp = sub.add_parser("benchmark", help="Run benchmarks")
    sp.add_argument("skill")
    sp.add_argument("--suite")
    sp.add_argument("--compare")
    sp.add_argument("--compare-sources", action="store_true")
    sp.add_argument("--compare-models")
    sp.set_defaults(func=cmd_benchmark)

    sp = sub.add_parser("update", help="Detect upstream changes")
    sp.add_argument("--provider")
    sp.set_defaults(func=cmd_update)

    sp = sub.add_parser("discover", help="Discover official skill sources")
    sp.add_argument("--provider")
    sp.set_defaults(func=cmd_discover)

    sp = sub.add_parser("export", help="Export the registry")
    sp.add_argument("--format", choices=["json", "yaml", "md"], default="json")
    sp.add_argument("--output", required=True)
    sp.set_defaults(func=cmd_export)

    sp = sub.add_parser("install", help="Install a skill into a target project")
    sp.add_argument("skill")
    sp.add_argument("--target", required=True)
    sp.add_argument("--symlink", action="store_true", help="Symlink skill directory instead of copying")
    sp.set_defaults(func=cmd_install)

    sp = sub.add_parser("uninstall", help="Uninstall a skill")
    sp.add_argument("skill")
    sp.add_argument("--target", required=True)
    sp.set_defaults(func=cmd_uninstall)

    sp = sub.add_parser("publish", help="Publish a staged skill")
    sp.add_argument("skill")
    sp.set_defaults(func=cmd_publish)

    sp = sub.add_parser("quarantine", help="Manually quarantine a skill")
    sp.add_argument("skill")
    sp.add_argument("--reason", required=True)
    sp.set_defaults(func=cmd_quarantine)

    sp = sub.add_parser("approve", help="Approve a quarantined skill")
    sp.add_argument("skill")
    sp.add_argument("--reason", required=True)
    sp.set_defaults(func=cmd_approve)

    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
