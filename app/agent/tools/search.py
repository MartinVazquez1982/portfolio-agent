from pathlib import Path
from langchain_core.tools import tool
import yaml

_KB_PATH = Path(__file__).parent.parent.parent / "knowledge_base"


def _read_md(filename: str) -> str:
    path = _KB_PATH / filename
    content = path.read_text(encoding="utf-8").strip()
    if not content:
        return "No information available yet."
    return content


@tool
def get_perfil() -> str:
    """Returns Martin's personal profile: contact info, tech stack, availability, spoken languages, and certifications."""
    path = _KB_PATH / "profile.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return yaml.dump(data, allow_unicode=True, default_flow_style=False)


@tool
def get_experiencia() -> str:
    """Returns Martin's work experience: companies, roles, responsibilities, and dates."""
    return _read_md("experience.md")


@tool
def get_proyectos() -> str:
    """Returns Martin's personal and professional projects, including tech stack and descriptions."""
    return _read_md("projects.md")


@tool
def get_comunidades() -> str:
    """Returns Martin's participation in tech communities, conferences, and events."""
    return _read_md("communities.md")


@tool
def get_preguntas_frecuentes() -> str:
    """Returns curated answers to frequently asked recruiter questions about Martin's profile, availability, and salary expectations."""
    return _read_md("qa.md")
