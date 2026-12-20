# Security Basics

## 1. Vulnerability

A vulnerability is a weakness in software, hardware, configuration, or processes that can be exploited and compromise security.

Examples:
- SQL Injection caused by unsafe SQL query construction.
- Weak authentication mechanisms.
- Unpatched software.
- Improper access controls.

## 2. Threat

A threat is a potential cause of an unwanted security incident. It may be an attacker, malicious software, human error, or environmental event.

Examples:
- An attacker attempting unauthorized access.
- Malware targeting sensitive files.
- Accidental deletion of important data.

## 3. Risk

Risk represents the potential for loss or damage when a threat exploits a vulnerability.

Risk assessment considers:
- Likelihood: how probable the event is.
- Impact: how severe the consequences could be.

A vulnerability does not automatically mean that a system has been compromised. Its risk depends on the context, exposure, and potential impact.

## 4. CIA Triad

The CIA Triad describes three fundamental information security objectives.

### Confidentiality
Ensures that information is accessible only to authorized individuals and systems.

Examples:
- Access controls.
- Encryption.
- Authentication.

### Integrity
Ensures that information remains accurate, complete, and protected against unauthorized modification.

Examples:
- Cryptographic hashes.
- Digital signatures.
- Change monitoring.

### Availability
Ensures that authorized users can access systems and information when needed.

Examples:
- Backups.
- Redundancy.
- Disaster recovery plans.

## 5. Security Best Practices

- Apply security updates and patches.
- Use strong authentication and multifactor authentication.
- Apply the principle of least privilege.
- Validate and safely handle user input.
- Use parameterized SQL queries to prevent SQL Injection.
- Encrypt sensitive information in transit and at rest.
- Protect credentials, tokens, and secrets.
- Maintain reliable backups and test recovery procedures.
- Monitor logs and investigate suspicious activity.
- Perform regular security assessments.
- Test only systems owned by the organization or explicitly authorized for assessment.

## Practical Example: SQL Injection

A query constructed through string concatenation can allow user input to alter SQL commands.

Using parameterized queries separates SQL instructions from user-provided values, reducing the risk of SQL Injection.

Security decisions should be based on evidence, application context, and documented risk rather than assumptions.
