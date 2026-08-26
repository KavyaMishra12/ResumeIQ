from dataclasses import dataclass, field


@dataclass
class JobDescription:
    title: str = ""
    required_skills: list[str] = field(default_factory=list)
    preferred_skills: list[str] = field(default_factory=list)
    experience: str = ""
    education: str = ""
    responsibilities: list[str] = field(default_factory=list)