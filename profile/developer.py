from dataclasses import dataclass, field

@dataclass
class Developer:
    name: str = "Tarun Puri"
    location: str = "Edmonton, Alberta, Canada"
    education: dict = field(default_factory=lambda: {
        "university": "MacEwan University",
        "degree": "BSc Computer Science",
        "specialization": "System and Information Security",
        "minor": "Cybersecurity Studies"
    })
    languages: list[str] = field(default_factory=lambda: [
        "Kotlin", "Python", "Java", "C#", "C", "JavaScript", "SQL", "HTML", "CSS"
    ])
    technologies: dict = field(default_factory=lambda: {
        "mobile": ["Android", "Jetpack Compose"],
        "backend": ["REST APIs", "Supabase", "PostgreSQL", "SQL Server"],
        "security": ["TOTP", "RBAC", "DNS", "HTTPS/TLS", "SPF", "DMARC"],
        "testing": ["pytest", "JavaScript tests"],
        "tools": ["Git", "GitHub", "Bash", "PowerShell"],
        "systems": ["Windows", "Linux", "macOS"]
    })
    projects: dict = field(default_factory=lambda: {
        "DomainGuard": "Domain security diagnostics",
        "DeferWiz": "Android exam deferral platform"
    })
    experience: dict = field(default_factory=lambda: {
        "VealthMedia": "Founder & Creative Director",
        "freelance": "Python bots and automation"
    })
    credentials: list[str] = field(default_factory=lambda: [
        "Oracle Cloud Infrastructure Architect Associate",
        "Microsoft Applied Skills: Entra identities and access",
        "Cisco Junior Cybersecurity Analyst Career Path",
        "Fortinet NSE 1"
    ])
    currently_building: str = "DomainGuard"
    interests: list[str] = field(default_factory=lambda: [
        "Secure software", "Android", "Networking", "Automation"
    ])
    learning: list[str] = field(default_factory=lambda: [
        "Cloud infrastructure", "Identity and access management"
    ])
    open_to: list[str] = field(default_factory=lambda: [
        "Internships", "Junior software roles", "Cybersecurity", "QA", "Technical support"
    ])
    work_location: list[str] = field(default_factory=lambda: [
        "Edmonton", "Remote within Canada"
    ])

tarun = Developer()
