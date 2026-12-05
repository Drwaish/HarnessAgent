from pathlib import Path
import yaml

SKILL_DIRS=[
    Path.cwd()/".agents"/"skills",
    Path.home()/".agents"/"skills"
]

def find_skills():
    skills = {}
    for skill_dir in SKILL_DIRS:
        for skill_file in sorted(skill_dir.glob("*/SKILL.md")):
            _, frontmatter, _ = skill_file.read_text(encoding="utf-8").split("---", 2)
            meta = yaml.safe_load(frontmatter)
            description = " ".join(meta.get("description", "").splitlines())
            skills[meta["name"]] = {"description": description, "path": str(skill_file)}
    return skills

SKILLS = find_skills()

def skill_prompt():
    return "\n".join([f"{name}: {info['description']}" for name, info in SKILLS.items()])

def read_skill(skill_name):
    skill_info = SKILLS.get(skill_name)
    if not skill_info:
        return f"Skill '{skill_name}' not found."
    skill_path = Path(skill_info["path"])
    if not skill_path.exists():
        return f"Skill file '{skill_path}' does not exist."
    return skill_path.read_text(encoding="utf-8")

if __name__=="__main__":
    print("Available skills:")
    for name, info in SKILLS.items():
        print(f"{name}: {info['description']}")
