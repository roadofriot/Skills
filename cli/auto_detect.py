#!/usr/bin/env python3
import json
import os
from pathlib import Path

# Mapping of file indicators to skill slugs/tags
FILE_INDICATORS = {
    # Flutter / Dart / Mobile
    "pubspec.yaml": ["dart", "flutter", "mobile-development"],
    "android/build.gradle": ["android", "java", "kotlin", "mobile-development"],
    "ios/Podfile": ["swift", "mobile-development"],
    
    # JavaScript / Node / Front-end / Frameworks
    "package.json": ["nodejs", "frontend-development"],
    "tsconfig.json": ["frontend-development"],
    "next.config.js": ["nextjs", "frontend-development"],
    "next.config.mjs": ["nextjs", "frontend-development"],
    "svelte.config.js": ["svelte", "frontend-development"],
    "vue.config.js": ["vue", "frontend-development"],
    "angular.json": ["angular", "frontend-development"],
    
    # Python
    "requirements.txt": ["python"],
    "pyproject.toml": ["python"],
    "Pipfile": ["python"],
    "setup.py": ["python"],
    
    # Rust / Go / C++ / C
    "Cargo.toml": ["rust"],
    "go.mod": ["go"],
    "CMakeLists.txt": ["cpp"],
    "Makefile": ["c", "cpp"],
    
    # DevOps / Infrastructure / Cloud
    "Dockerfile": ["docker"],
    "docker-compose.yml": ["docker"],
    "docker-compose.yaml": ["docker"],
    "main.tf": ["terraform", "devops"],
    "variables.tf": ["terraform", "devops"],
    ".github/workflows": ["github-actions", "ci-cd", "devops"],
    "vercel.json": ["vercel", "devops"],
    "wrangler.toml": ["cloudflare", "devops"],
    "app.yaml": ["gcp", "devops"],
    
    # Database
    "prisma/schema.prisma": ["database-design", "database-migrations"],
    "schema.sql": ["database-design", "sql"],
}

# Mapping of file extensions to skill slugs/tags
EXTENSION_INDICATORS = {
    ".dart": ["dart"],
    ".py": ["python"],
    ".rs": ["rust"],
    ".go": ["go"],
    ".ts": ["frontend-development"],
    ".tsx": ["react", "frontend-development"],
    ".jsx": ["react", "frontend-development"],
    ".vue": ["vue", "frontend-development"],
    ".svelte": ["svelte", "frontend-development"],
    ".kt": ["kotlin"],
    ".swift": ["swift"],
    ".cpp": ["cpp"],
    ".cc": ["cpp"],
    ".c": ["c"],
    ".java": ["java"],
    ".tf": ["terraform"],
    ".sql": ["postgresql", "sqlite", "database-design"],
}

def analyze_package_json(path):
    """Scan package.json dependencies to refine framework matching."""
    tags = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
        
        mappings = {
            "react": ["react"],
            "vue": ["vue"],
            "@angular/core": ["angular"],
            "svelte": ["svelte"],
            "next": ["nextjs"],
            "@nestjs/core": ["nestjs"],
            "express": ["express"],
            "react-native": ["react-native"],
            "expo": ["expo"],
            "supabase": ["supabase"],
            "mongodb": ["mongodb"],
            "redis": ["redis"],
            "graphql": ["graphql"],
            "@tailwindcss/cli": ["frontend-development"],
            "tailwindcss": ["frontend-development"],
        }
        
        for dep_name, matching_tags in mappings.items():
            if dep_name in deps:
                tags.extend(matching_tags)
    except Exception:
        pass
    return tags

def analyze_python_deps(path):
    """Scan python requirements / pyproject.toml to refine framework matching."""
    tags = []
    try:
        content = path.read_text(encoding="utf-8").lower()
        if "fastapi" in content:
            tags.append("fastapi")
        if "django" in content:
            tags.append("django")
        if "supabase" in content:
            tags.append("supabase")
        if "psycopg" in content:
            tags.append("postgresql")
        if "pymongo" in content:
            tags.append("mongodb")
    except Exception:
        pass
    return tags

def detect_project_tags(target_dir):
    """Scan the target directory recursively to gather indicator tags."""
    root = Path(target_dir).resolve()
    detected_tags = set()
    
    # 1. Walk files and look for exact configuration files
    count = 0
    max_scan_files = 1000
    
    for path in root.rglob("*"):
        # Skip common ignored dirs
        if any(part.startswith(".") or part in ("node_modules", "build", "ios", "android", "venv", ".venv", "env", "target") for part in path.parts):
            continue
            
        if path.is_file():
            count += 1
            if count > max_scan_files:
                break
                
            # Check file name matches
            name = path.name
            if name in FILE_INDICATORS:
                detected_tags.update(FILE_INDICATORS[name])
                
            # Check parent folder patterns
            for parent_pattern, parent_tags in FILE_INDICATORS.items():
                if "/" in parent_pattern:
                    if str(path).endswith(parent_pattern):
                        detected_tags.update(parent_tags)
            
            # Analyze package.json details
            if name == "package.json":
                detected_tags.update(analyze_package_json(path))
                
            # Analyze python dependencies
            if name in ("requirements.txt", "pyproject.toml"):
                detected_tags.update(analyze_python_deps(path))
                
            # Check file extensions
            ext = path.suffix
            if ext in EXTENSION_INDICATORS:
                detected_tags.update(EXTENSION_INDICATORS[ext])
                
        elif path.is_dir():
            # Check special directories
            if path.name == ".git":
                detected_tags.update(["git", "github"])
                
    return list(detected_tags)

def match_skills(detected_tags, registry_skills):
    """Match detected tags with registry skills based on name, capabilities, and tags."""
    matched_skills = []
    
    for skill in registry_skills:
        skill_name = skill["name"]
        skill_tags = [t.lower() for t in skill.get("tags", [])]
        skill_triggers = [t.lower() for t in skill.get("triggers", [])]
        skill_capabilities = [c.lower() for c in skill.get("capabilities", [])]
        
        # Check if the skill name directly matches a detected tag
        is_match = False
        for tag in detected_tags:
            tag_lower = tag.lower()
            if tag_lower == skill_name or tag_lower in skill_tags or tag_lower in skill_triggers:
                is_match = True
                break
                
        # Also check capability matches
        if not is_match:
            for cap in skill_capabilities:
                if any(tag.lower() in cap for tag in detected_tags):
                    is_match = True
                    break
                    
        if is_match:
            matched_skills.append(skill)
            
    return matched_skills

def main(target_dir, registry_path):
    if not os.path.exists(registry_path):
        print(json.dumps({"error": f"Registry path {registry_path} not found"}))
        return
        
    try:
        with open(registry_path, "r", encoding="utf-8") as f:
            registry_data = json.load(f)
        skills = registry_data.get("skills", [])
    except Exception as e:
        print(json.dumps({"error": f"Failed to load registry: {e}"}))
        return
        
    detected_tags = detect_project_tags(target_dir)
    # Always include core engineering tags by default
    detected_tags.extend(["debugging", "testing", "architecture", "coding", "git"])
    
    matched = match_skills(detected_tags, skills)
    
    result = {
        "target_dir": str(target_dir),
        "detected_tags": list(set(detected_tags)),
        "matches": [
            {
                "name": s["name"],
                "version": s["version"],
                "category": s["category"],
                "description": s["description"],
                "path": s["path"]
            }
            for s in matched
        ]
    }
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    reg = sys.argv[2] if len(sys.argv) > 2 else "registry/skills.json"
    main(target, reg)
