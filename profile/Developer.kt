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
