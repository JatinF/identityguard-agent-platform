"""Architecture diagram definitions.

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-architecture": {
        "title": "IdentityGuard: investigate, decide, approve, act, verify",
        "subtitle": "Accounts are fixtures (SYN-USER-ALEX, real_accounts: 0). Policy runs "
        "outside the model. A tool report alone never closes a case.",
        "rows": [
            {
                "label": "Request",
                "color": "blue",
                "chain": True,
                "boxes": [
                    ("op", "Operator", "bearer token", "white"),
                    ("api", "FastAPI /v1", None, "blue"),
                    ("pr", "Principal", "tenant + role from the token", "blue"),
                ],
            },
            {
                "label": "LangGraph investigation (SQLite checkpoint)",
                "color": "purple",
                "chain": True,
                "boxes": [
                    ("ev", "Tenant evidence", "scoped to one tenant", "purple"),
                    ("mdl", "Structured\nrecommendation", "model output", "purple"),
                    ("pol", "Policy", "outside the model", "red"),
                ],
            },
            {
                "label": "Human approval and action",
                "color": "green",
                "chain": True,
                "boxes": [
                    ("wait", "AWAITING_APPROVAL", "arguments persisted\nexpiry set", "yellow"),
                    ("hum", "Different approver", "same tenant", "white"),
                    ("re", "Reauthorize", "on resume", "orange"),
                    ("tool", "suspend-account", None, "green"),
                    ("read", "Reread account", "VERIFIED or UNVERIFIED", "green"),
                ],
            },
        ],
        "edges": [
            ("pr", "ev", None),
            ("pol", "wait", "high risk"),
        ],
        "notes": ["Deployment decision NO-GO: Step Functions not executed, dev tokens not "
                  "replaced, no hosted model called."],
    },
    "sketch-run-states": {
        "title": "Run states",
        "subtitle": "Every run ends in exactly one state. Only VERIFIED means the account "
        "was suspended.",
        "rows": [
            {
                "label": None,
                "boxes": [("run", "RUNNING", None, "blue")],
            },
            {
                "label": "Stops before approval",
                "color": "gray",
                "boxes": [
                    ("den1", "DENIED", "policy denies", "red"),
                    ("noa", "NO_ACTION", "nothing proposed", "gray"),
                    ("evr", "EVIDENCE_REJECTED", "citation missing", "red"),
                    ("fail", "FAILED", "model retries exhausted", "red"),
                    ("wait", "AWAITING_APPROVAL", "high-risk action", "yellow"),
                ],
            },
            {
                "label": "After approval is requested",
                "color": "gray",
                "boxes": [
                    ("rej", "REJECTED", "approver says no", "gray"),
                    ("exp", "EXPIRED", "past expiry", "gray"),
                    ("den2", "DENIED", "reauthorize fails", "red"),
                    ("unv", "UNVERIFIED", "tool and reread disagree", "orange"),
                    ("ver", "VERIFIED", "reread shows suspended", "green"),
                ],
            },
        ],
        "edges": [
            ("run", "den1", None),
            ("run", "noa", None),
            ("run", "evr", None),
            ("run", "fail", None),
            ("run", "wait", None),
            ("wait", "rej", None),
            ("wait", "exp", None),
            ("wait", "den2", None),
            ("wait", "unv", None),
            ("wait", "ver", None),
        ],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
