<p align="center">
  <img src="./assets/header.svg" alt="Tarun Puri — Software development and cybersecurity" width="100%">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/purit/"><img height="26" src="https://img.shields.io/badge/LinkedIn-0e76a8?style=flat-square&amp;logo=linkedin&amp;logoColor=white" alt="Connect on LinkedIn"></a>
  &nbsp;
  <a href="mailto:tarun1puri@gmail.com"><img height="26" src="https://img.shields.io/badge/Email-263b50?style=flat-square&amp;logo=gmail&amp;logoColor=white" alt="Send me an email"></a>
</p>

<p align="center">
  <a href="https://github.com/PuriiTarun?tab=followers"><img src="https://img.shields.io/github/followers/PuriiTarun?style=flat-square&amp;logo=github&amp;logoColor=8cc9ef&amp;label=Followers&amp;labelColor=101827&amp;color=237b83&amp;cacheSeconds=300" alt="GitHub followers"></a>
  <a href="https://github.com/PuriiTarun?tab=repositories"><img src="https://img.shields.io/github/stars/PuriiTarun?style=flat-square&amp;logo=github&amp;logoColor=8cc9ef&amp;label=Stars%20earned&amp;labelColor=101827&amp;color=237b83&amp;cacheSeconds=300" alt="GitHub stars earned"></a>
  <a href="https://github.com/PuriiTarun?tab=repositories"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2FPuriiTarun&amp;query=%24.public_repos&amp;label=Public%20repos&amp;style=flat-square&amp;logo=github&amp;logoColor=8cc9ef&amp;labelColor=101827&amp;color=237b83&amp;cacheSeconds=300" alt="Public repositories"></a>
</p>

## Hi there 👋

I'm a Computer Science student at **MacEwan University** in Edmonton, Alberta, specializing in System and Information Security with a minor in Cybersecurity Studies.

I like building tools that make complicated technical problems easier to understand and solve. My projects range from native Android applications to Python-based security diagnostics, with an emphasis on authentication, reliable software and practical user experiences.

Outside of university, I'm the founder of **Vealth Media**, where I lead digital projects and work directly with clients, from understanding their requirements to delivering the finished work.

### A little more about me

My developer profile, in a few different languages. Expand any version to explore.

<details open>
<summary><b>JSON · profile.json</b></summary>

```json
{
  "name": "Tarun Puri",
  "location": "Edmonton, Alberta, Canada",
  "education": {
    "university": "MacEwan University",
    "degree": "BSc Computer Science",
    "specialization": "System and Information Security",
    "minor": "Cybersecurity Studies"
  },
  "languages": ["Kotlin", "Python", "Java", "C#", "C", "JavaScript", "SQL", "HTML", "CSS"],
  "technologies": {
    "mobile": ["Android", "Jetpack Compose"],
    "backend": ["REST APIs", "Supabase", "PostgreSQL", "SQL Server"],
    "security": ["TOTP", "RBAC", "DNS", "HTTPS/TLS", "SPF", "DMARC"],
    "testing": ["pytest", "JavaScript tests"],
    "tools": ["Git", "GitHub", "Bash", "PowerShell"],
    "systems": ["Windows", "Linux", "macOS"]
  },
  "projects": {
    "DomainGuard": "Domain security diagnostics",
    "DeferWiz": "Android exam deferral platform"
  },
  "experience": {
    "VealthMedia": "Founder & Creative Director",
    "freelance": "Python bots and automation"
  },
  "credentials": ["Oracle Cloud Infrastructure Architect Associate", "Microsoft Applied Skills: Entra identities and access", "Cisco Junior Cybersecurity Analyst Career Path", "Fortinet NSE 1"],
  "currentlyBuilding": "DomainGuard",
  "interests": ["Secure software", "Android", "Networking", "Automation"],
  "learning": ["Cloud infrastructure", "Identity and access management"],
  "openTo": ["Internships", "Junior software roles", "Cybersecurity", "QA", "Technical support"],
  "workLocation": ["Edmonton", "Remote within Canada"]
}
```

</details>

<details>
<summary><b>Kotlin · Developer.kt</b></summary>

```kotlin
object Tarun {
    val name = "Tarun Puri"
    val location = "Edmonton, Alberta, Canada"

    object Education {
        val university = "MacEwan University"
        val degree = "BSc Computer Science"
        val specialization = "System and Information Security"
        val minor = "Cybersecurity Studies"
    }

    val languages = listOf("Kotlin", "Python", "Java", "C#", "C", "JavaScript", "SQL", "HTML", "CSS")

    object Stack {
        val mobile   = listOf("Android", "Jetpack Compose")
        val backend  = listOf("REST APIs", "Supabase", "PostgreSQL", "SQL Server")
        val security = listOf("TOTP", "RBAC", "DNS", "HTTPS/TLS", "SPF", "DMARC")
        val testing  = listOf("pytest", "JavaScript tests")
        val tools    = listOf("Git", "GitHub", "Bash", "PowerShell")
        val systems  = listOf("Windows", "Linux", "macOS")
    }

    val projects = mapOf(
        "DomainGuard" to "Domain security diagnostics",
        "DeferWiz" to "Android exam deferral platform"
    )

    val experience = mapOf(
        "Vealth Media" to "Founder & Creative Director",
        "Freelance" to "Python bots and automation"
    )

    val credentials = listOf(
        "Oracle Cloud Infrastructure Architect Associate",
        "Microsoft Applied Skills: Entra identities and access",
        "Cisco Junior Cybersecurity Analyst Career Path",
        "Fortinet NSE 1"
    )

    val currentlyBuilding = "DomainGuard"
    val interests = listOf("Secure software", "Android", "Networking", "Automation")
    val learning = listOf("Cloud infrastructure", "Identity and access management")
    val openTo = listOf("Internships", "Junior software roles", "Cybersecurity", "QA", "Technical support")
    val workLocation = listOf("Edmonton", "Remote within Canada")

    fun connect() = "Let's build something useful."
}
```

</details>

<details>
<summary><b>Python · developer.py</b></summary>

```python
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
```

</details>

<details>
<summary><b>Java · Developer.java</b></summary>

```java
import java.util.List;
import java.util.Map;

class Developer {
    String name = "Tarun Puri";
    String location = "Edmonton, Alberta, Canada";

    Map<String, String> education = Map.of(
        "university", "MacEwan University",
        "degree", "BSc Computer Science",
        "specialization", "System and Information Security",
        "minor", "Cybersecurity Studies"
    );

    List<String> languages = List.of(
        "Kotlin", "Python", "Java", "C#", "C", "JavaScript", "SQL", "HTML", "CSS"
    );

    Map<String, List<String>> technologies = Map.of(
        "mobile", List.of("Android", "Jetpack Compose"),
        "backend", List.of("REST APIs", "Supabase", "PostgreSQL", "SQL Server"),
        "security", List.of("TOTP", "RBAC", "DNS", "HTTPS/TLS", "SPF", "DMARC"),
        "testing", List.of("pytest", "JavaScript tests"),
        "tools", List.of("Git", "GitHub", "Bash", "PowerShell"),
        "systems", List.of("Windows", "Linux", "macOS")
    );

    Map<String, String> projects = Map.of(
        "DomainGuard", "Domain security diagnostics",
        "DeferWiz", "Android exam deferral platform"
    );

    Map<String, String> experience = Map.of(
        "VealthMedia", "Founder & Creative Director",
        "freelance", "Python bots and automation"
    );

    List<String> credentials = List.of(
        "Oracle Cloud Infrastructure Architect Associate",
        "Microsoft Applied Skills: Entra identities and access",
        "Cisco Junior Cybersecurity Analyst Career Path",
        "Fortinet NSE 1"
    );

    String currentlyBuilding = "DomainGuard";
    List<String> interests = List.of("Secure software", "Android", "Networking", "Automation");
    List<String> learning = List.of("Cloud infrastructure", "Identity and access management");
    List<String> openTo = List.of("Internships", "Junior software roles", "Cybersecurity", "QA", "Technical support");
    List<String> workLocation = List.of("Edmonton", "Remote within Canada");

    String connect() {
        return "Let's build something useful.";
    }
}
```

</details>

<details>
<summary><b>C# · Developer.cs</b></summary>

```csharp
var tarun = new
{
    Name = "Tarun Puri",
    Location = "Edmonton, Alberta, Canada",
    Education = new
    {
        University = "MacEwan University",
        Degree = "BSc Computer Science",
        Specialization = "System and Information Security",
        Minor = "Cybersecurity Studies"
    },
    Languages = new[] { "Kotlin", "Python", "Java", "C#", "C", "JavaScript", "SQL", "HTML", "CSS" },
    Technologies = new
    {
        Mobile = new[] { "Android", "Jetpack Compose" },
        Backend = new[] { "REST APIs", "Supabase", "PostgreSQL", "SQL Server" },
        Security = new[] { "TOTP", "RBAC", "DNS", "HTTPS/TLS", "SPF", "DMARC" },
        Testing = new[] { "pytest", "JavaScript tests" },
        Tools = new[] { "Git", "GitHub", "Bash", "PowerShell" },
        Systems = new[] { "Windows", "Linux", "macOS" }
    },
    Projects = new
    {
        DomainGuard = "Domain security diagnostics",
        DeferWiz = "Android exam deferral platform"
    },
    Experience = new
    {
        VealthMedia = "Founder & Creative Director",
        Freelance = "Python bots and automation"
    },
    Credentials = new[]
    {
        "Oracle Cloud Infrastructure Architect Associate",
        "Microsoft Applied Skills: Entra identities and access",
        "Cisco Junior Cybersecurity Analyst Career Path",
        "Fortinet NSE 1"
    },
    CurrentlyBuilding = "DomainGuard",
    Interests = new[] { "Secure software", "Android", "Networking", "Automation" },
    Learning = new[] { "Cloud infrastructure", "Identity and access management" },
    OpenTo = new[] { "Internships", "Junior software roles", "Cybersecurity", "QA", "Technical support" },
    WorkLocation = new[] { "Edmonton", "Remote within Canada" }
};
```

</details>

<details>
<summary><b>C · developer.c</b></summary>

```c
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
```

</details>

<details>
<summary><b>JavaScript · developer.js</b></summary>

```javascript
const tarun = {
  name: "Tarun Puri",
  location: "Edmonton, Alberta, Canada",
  education: {
    university: "MacEwan University",
    degree: "BSc Computer Science",
    specialization: "System and Information Security",
    minor: "Cybersecurity Studies"
  },
  languages: ["Kotlin", "Python", "Java", "C#", "C", "JavaScript", "SQL", "HTML", "CSS"],
  technologies: {
    mobile: ["Android", "Jetpack Compose"],
    backend: ["REST APIs", "Supabase", "PostgreSQL", "SQL Server"],
    security: ["TOTP", "RBAC", "DNS", "HTTPS/TLS", "SPF", "DMARC"],
    testing: ["pytest", "JavaScript tests"],
    tools: ["Git", "GitHub", "Bash", "PowerShell"],
    systems: ["Windows", "Linux", "macOS"]
  },
  projects: {
    DomainGuard: "Domain security diagnostics",
    DeferWiz: "Android exam deferral platform"
  },
  experience: {
    VealthMedia: "Founder & Creative Director",
    freelance: "Python bots and automation"
  },
  credentials: ["Oracle Cloud Infrastructure Architect Associate", "Microsoft Applied Skills: Entra identities and access", "Cisco Junior Cybersecurity Analyst Career Path", "Fortinet NSE 1"],
  currentlyBuilding: "DomainGuard",
  interests: ["Secure software", "Android", "Networking", "Automation"],
  learning: ["Cloud infrastructure", "Identity and access management"],
  openTo: ["Internships", "Junior software roles", "Cybersecurity", "QA", "Technical support"],
  workLocation: ["Edmonton", "Remote within Canada"]
};

const connect = () => "Let's build something useful.";
```

</details>

<details>
<summary><b>SQL · developer.sql</b></summary>

```sql
-- Developer profile as a single SQL result row
SELECT
    'Tarun Puri' AS name,
    'Edmonton, Alberta, Canada' AS location,
    'MacEwan University' AS university,
    'BSc Computer Science' AS degree,
    'System and Information Security' AS specialization,
    'Cybersecurity Studies' AS minor,
    'Kotlin, Python, Java, C#, C, JavaScript, SQL, HTML, CSS' AS languages,
    'Android, Jetpack Compose' AS mobile,
    'REST APIs, Supabase, PostgreSQL, SQL Server' AS backend,
    'TOTP, RBAC, DNS, HTTPS/TLS, SPF, DMARC' AS security,
    'pytest, JavaScript tests' AS testing,
    'Git, GitHub, Bash, PowerShell' AS tools,
    'Windows, Linux, macOS' AS systems,
    'DomainGuard — Domain security diagnostics; DeferWiz — Android exam deferral platform' AS projects,
    'Vealth Media — Founder & Creative Director; Freelance — Python bots and automation' AS experience,
    'Oracle Cloud Infrastructure Architect Associate; Microsoft Applied Skills: Entra identities and access; Cisco Junior Cybersecurity Analyst Career Path; Fortinet NSE 1' AS credentials,
    'DomainGuard' AS currently_building,
    'Secure software, Android, Networking, Automation' AS interests,
    'Cloud infrastructure, Identity and access management' AS learning,
    'Internships, Junior software roles, Cybersecurity, QA, Technical support' AS open_to,
    'Edmonton, Remote within Canada' AS work_location;
```

</details>

<details>
<summary><b>HTML &amp; CSS · developer.html / style.css</b></summary>

```html
<article class="developer-profile">
  <h1>Tarun Puri</h1>
  <p>Edmonton, Alberta, Canada</p>

  <section>
    <h2>Education</h2>
    <p>BSc Computer Science · MacEwan University</p>
    <p>System and Information Security · Cybersecurity Studies minor</p>
  </section>

  <section>
    <h2>Languages</h2>
    <p>Kotlin · Python · Java · C# · C · JavaScript · SQL · HTML · CSS</p>
    <h2>Technical stack</h2>
    <dl>
      <dt>Mobile</dt>
      <dd>Android, Jetpack Compose</dd>
      <dt>Backend</dt>
      <dd>REST APIs, Supabase, PostgreSQL, SQL Server</dd>
      <dt>Security</dt>
      <dd>TOTP, RBAC, DNS, HTTPS/TLS, SPF, DMARC</dd>
      <dt>Testing</dt>
      <dd>pytest, JavaScript tests</dd>
      <dt>Tools</dt>
      <dd>Git, GitHub, Bash, PowerShell</dd>
      <dt>Systems</dt>
      <dd>Windows, Linux, macOS</dd>
    </dl>
  </section>

  <section>
    <h2>Projects</h2>
    <a href="https://github.com/PuriiTarun/DomainGuard">DomainGuard</a>
    <p>Domain security diagnostics</p>
    <h3>DeferWiz</h3>
    <p>Android exam deferral platform</p>
  </section>

  <section>
    <h2>Experience</h2>
    <p>Vealth Media · Founder &amp; Creative Director</p>
    <p>Freelance · Python bots and automation</p>
    <h2>Credentials</h2>
    <ul>
      <li>Oracle Cloud Infrastructure Architect Associate</li>
      <li>Microsoft Applied Skills: Entra identities and access</li>
      <li>Cisco Junior Cybersecurity Analyst Career Path</li>
      <li>Fortinet NSE 1</li>
    </ul>
  </section>

  <section>
    <h2>Currently building</h2>
    <p>DomainGuard</p>
    <p>Interests: Secure software, Android, Networking, Automation</p>
    <p>Learning: Cloud infrastructure, Identity and access management</p>
    <p>Open to: Internships, Junior software roles, Cybersecurity, QA, Technical support</p>
    <p>Work location: Edmonton or remote within Canada</p>
  </section>
</article>
```

```css
/* A theme for the developer profile above. */
.developer-profile {
    --background: #0b1020;
    --surface: #101827;
    --text: #f4f8ff;
    --accent: #65d5f4;
    --highlight: #59e4b0;
    max-width: 960px;
    margin-inline: auto;
    padding: 2rem;
    color: var(--text);
    background: var(--background);
    border: 1px solid #34485e;
    border-radius: 1rem;
    font-family: system-ui, sans-serif;
}

.developer-profile section {
    margin-block: 1.5rem;
    padding: 1rem;
    background: var(--surface);
    border-radius: .75rem;
}

.developer-profile h2,
.developer-profile dt {
    color: var(--accent);
}

.developer-profile a {
    color: var(--highlight);
}
```

</details>

I'm open to internships and junior opportunities in software development, cybersecurity, QA and technical support in Edmonton or remotely within Canada.

## 🚀 Featured projects

### [DomainGuard](https://github.com/PuriiTarun/DomainGuard) — Domain security diagnostics

I built DomainGuard to help website owners understand the technical configuration behind their websites and email services without needing to be security specialists.

[![Python](https://img.shields.io/badge/Python-263b50?style=flat-square&logo=python&logoColor=white)](https://github.com/PuriiTarun/DomainGuard)
![JavaScript](https://img.shields.io/badge/JavaScript-263b50?style=flat-square&logo=javascript&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-263b50?style=flat-square&logo=pytest&logoColor=white)

<a href="https://github.com/PuriiTarun/DomainGuard">
  <img src="https://raw.githubusercontent.com/PuriiTarun/DomainGuard/main/docs/readme/website-preview.webp" alt="DomainGuard web interface with illustrative example report" width="100%">
</a>

- Built a Python assessment engine, CLI, local API and web interface for DNS, email configuration, HTTPS/TLS and HTTP security headers.
- Implemented input validation, network address screening, verified TLS connections and structured reporting with practical action plans.
- Published a hosted DNS and email diagnostic tool; the full assessment engine runs locally.

| Python tests | JavaScript tests | Python coverage |
| :---: | :---: | :---: |
| **317 passed** | **65 passed** | **92%** |

<sub>Verification baseline: November 27, 2026. Two Linux-specific Python tests were skipped on Windows. See the repository for methodology and current results.</sub>

**[View source ↗](https://github.com/PuriiTarun/DomainGuard)** · **[Try the hosted tool ↗](https://domainguard-check.vercel.app/)**

### DeferWiz — Android exam deferral platform

A university team project designed to simplify how students submit exam deferrals and how faculty and administrators manage them.

![Kotlin](https://img.shields.io/badge/Kotlin-263b50?style=flat-square&logo=kotlin&logoColor=white)
![Jetpack Compose](https://img.shields.io/badge/Jetpack_Compose-263b50?style=flat-square&logo=jetpackcompose&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-263b50?style=flat-square&logo=supabase&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-263b50?style=flat-square&logo=postgresql&logoColor=white)

- Developed Android interfaces and workflows for students, faculty and administrators.
- Worked on TOTP-based two-factor authentication, role-based access, database integration and real-time updates.
- Contributed to application testing, debugging and accessibility.

**2nd place out of 32 teams** — MacEwan University software engineering competition.

<sub>Academic team project; no public source link is currently listed.</sub>

## 🧰 My toolbox

**Programming languages**

[![Kotlin, Python, Java, C sharp, C, JavaScript, HTML and CSS](https://skillicons.dev/icons?i=kotlin,python,java,cs,c,js,html,css&perline=8)](https://skillicons.dev)

**Development, databases and version control**

[![Android Studio, .NET, PostgreSQL, Supabase, Git, GitHub, Visual Studio and Linux](https://skillicons.dev/icons?i=androidstudio,dotnet,postgres,supabase,git,github,visualstudio,linux&perline=8)](https://skillicons.dev)

| Area | Technologies and concepts |
| :--- | :--- |
| Mobile development | Kotlin, Jetpack Compose, Android navigation and state management |
| Backend & data | Python, REST APIs, SQL, PostgreSQL, SQL Server, Supabase |
| Security & networking | TOTP, role-based access, DNS, TLS, SPF, DMARC |
| Testing & automation | pytest, JavaScript tests, Bash, PowerShell, Git |
| Systems & cloud learning | Windows, Linux, macOS, Oracle Cloud Infrastructure, Microsoft Entra |

## 🎓 Certifications & learning

| Credential | Issuer |
| :--- | :--- |
| Oracle Cloud Infrastructure Architect Associate | Oracle |
| Applied Skills — Microsoft Entra identities and access | Microsoft |
| Junior Cybersecurity Analyst Career Path | Cisco Networking Academy |
| NSE 1 | Fortinet |

## 📊 GitHub activity

<p align="center">
  <a href="https://github.com/PuriiTarun">
    <img src="https://streak-stats.demolab.com/?user=PuriiTarun&amp;theme=dark&amp;background=101827&amp;border=34485e&amp;ring=65d5f4&amp;fire=59e4b0&amp;currStreakLabel=78e2c0&amp;sideLabels=b6c7db&amp;dates=a4b5c8&amp;currStreakNum=f0f6fc&amp;sideNums=f0f6fc&amp;stroke=34485e" alt="GitHub contribution streak" width="490">
  </a>
</p>

<p align="center">
  <a href="https://github.com/PuriiTarun">
    <img src="https://github-readme-activity-graph.vercel.app/graph?username=PuriiTarun&amp;bg_color=101827&amp;color=b6c7db&amp;line=65d5f4&amp;point=59e4b0&amp;area=true&amp;hide_border=true" alt="Recent GitHub contribution activity" width="100%">
  </a>
</p>

<sub>Contribution graphics reflect data available to their providers, not proficiency or total time spent coding.</sub>

---

<p align="center">
  Interested in building useful software, solving technical problems or collaborating on a project?<br>
  <a href="https://www.linkedin.com/in/purit/">LinkedIn</a> ·
  <a href="mailto:tarun1puri@gmail.com">Email</a> ·
  <a href="https://github.com/PuriiTarun?tab=repositories">Repositories</a>
</p>

<!-- Design inspiration: CyrisXD/CyrisXD, Thaiane/Thaiane, anmol098/anmol098, ddroid/ddroid. Original banner and profile content. -->
