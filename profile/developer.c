typedef struct {
    const char *name;
    const char *location;
    const char *university;
    const char *degree;
    const char *specialization;
    const char *minor;
    const char *languages[9];
    const char *mobile[2];
    const char *backend[4];
    const char *security[6];
    const char *testing[2];
    const char *tools[4];
    const char *systems[3];
    const char *projects[2];
    const char *experience[2];
    const char *credentials[4];
    const char *currently_building;
    const char *interests[4];
    const char *learning[2];
    const char *open_to[5];
    const char *work_location[2];
} Developer;

const Developer tarun = {
    .name = "Tarun Puri",
    .location = "Edmonton, Alberta, Canada",
    .university = "MacEwan University",
    .degree = "BSc Computer Science",
    .specialization = "System and Information Security",
    .minor = "Cybersecurity Studies",
    .languages = { "Kotlin", "Python", "Java", "C#", "C", "JavaScript", "SQL", "HTML", "CSS" },
    .mobile = { "Android", "Jetpack Compose" },
    .backend = { "REST APIs", "Supabase", "PostgreSQL", "SQL Server" },
    .security = { "TOTP", "RBAC", "DNS", "HTTPS/TLS", "SPF", "DMARC" },
    .testing = { "pytest", "JavaScript tests" },
    .tools = { "Git", "GitHub", "Bash", "PowerShell" },
    .systems = { "Windows", "Linux", "macOS" },
    .projects = {
        "DomainGuard — Domain security diagnostics",
        "DeferWiz — Android exam deferral platform"
    },
    .experience = {
        "Vealth Media — Founder & Creative Director",
        "Freelance — Python bots and automation"
    },
    .credentials = {
        "Oracle Cloud Infrastructure Architect Associate",
        "Microsoft Applied Skills: Entra identities and access",
        "Cisco Junior Cybersecurity Analyst Career Path",
        "Fortinet NSE 1"
    },
    .currently_building = "DomainGuard",
    .interests = { "Secure software", "Android", "Networking", "Automation" },
    .learning = { "Cloud infrastructure", "Identity and access management" },
    .open_to = { "Internships", "Junior software roles", "Cybersecurity", "QA", "Technical support" },
    .work_location = { "Edmonton", "Remote within Canada" }
};
