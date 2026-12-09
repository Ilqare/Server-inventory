\# Security review (OWASP Top 10:2025)



| Finding | OWASP category | Fix |

|---------|----------------|-----|

| Anyone could create, update or delete servers | A01 Broken Access Control | Write endpoints require an X-API-Key header; the key comes from the API\_KEY environment variable and is compared in constant time. If the key is not configured, all writes are rejected. |

| Container ran as root | A02 Security Misconfiguration | Dockerfile creates a normal user (appuser); CI checks that the container does not run as root. |

| Dependencies were never checked for known vulnerabilities | A03 Software Supply Chain Failures | CI job runs pip-audit on requirements.txt on every push. |

| The role field had no length limit | A05 Injection (input validation) | Pydantic limits role to 50 characters. SQL injection is already prevented because SQLAlchemy sends parameterized queries. |

| Security events were not recorded | A09 Logging \& Alerting Failures | Rejected requests and every create, update and delete are logged. |

| Invalid input could cause confusing errors | A10 Mishandling of Exceptional Conditions | API returns clear 401, 404 and 422 responses; the console app catches API errors instead of crashing. |



\## Known limitations

\- One shared API key, no per-user accounts or roles.

\- No HTTPS or rate limiting; a real deployment would put a reverse proxy in front.

\- Reading data is public by design in this small project.

