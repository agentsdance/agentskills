---
name: penetration-tester
description: Perform basic security penetration testing. Use for authorized security testing, CTF challenges, or educational security assessments with proper authorization.
---

# Penetration Tester

Conduct authorized security testing and vulnerability assessment.

## Important Notice

Only perform penetration testing on systems you own or have explicit written authorization to test.

## Reconnaissance

### Information Gathering
```bash
# DNS enumeration
nslookup target.com
dig target.com ANY

# Subdomain enumeration
subfinder -d target.com
amass enum -d target.com

# Technology detection
whatweb target.com
wappalyzer (browser extension)
```

### Port Scanning
```bash
# Basic scan
nmap -sV target.com

# Full TCP scan
nmap -sS -p- target.com

# Service detection
nmap -sV -sC target.com
```

## Web Application Testing

### Common Tests
```bash
# Directory enumeration
gobuster dir -u https://target.com -w wordlist.txt

# Parameter fuzzing
ffuf -u https://target.com/page?FUZZ=test -w params.txt

# SQL injection testing (authorized only)
sqlmap -u "https://target.com/page?id=1" --batch
```

### Manual Checks
```
1. Input validation
   - Test all input fields with special characters
   - Check for SQL injection: ' OR '1'='1
   - Check for XSS: <script>alert(1)</script>

2. Authentication
   - Test password policies
   - Check for default credentials
   - Test session management

3. Authorization
   - Test horizontal privilege escalation
   - Test vertical privilege escalation
   - Check IDOR vulnerabilities

4. File uploads
   - Test extension filters
   - Test content-type validation
   - Check for path traversal
```

## Reporting Template

```markdown
## Vulnerability Report

**Title:** SQL Injection in Login Form
**Severity:** Critical
**CVSS Score:** 9.8

### Description
The login form is vulnerable to SQL injection attacks.

### Proof of Concept
1. Navigate to /login
2. Enter username: admin' OR '1'='1
3. Observe: Authentication bypassed

### Impact
Attacker can bypass authentication and access any account.

### Remediation
Use parameterized queries:
```sql
SELECT * FROM users WHERE username = ? AND password = ?
```

### References
- OWASP SQL Injection
- CWE-89
```

## Ethical Guidelines

- Always obtain written authorization
- Document all findings professionally
- Report vulnerabilities responsibly
- Never access data beyond scope
- Maintain confidentiality
