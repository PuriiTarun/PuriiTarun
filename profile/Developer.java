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
