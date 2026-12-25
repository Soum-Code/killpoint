"""Build src/killpoint/tasks.json from UndoBench's tool schemas and hand-written expected calls.

Usage: python evals/build_tasks.py <undobench checkout>

Source: github.com/tradertanmay/undobench, commit 4a25c4f, licences in third_party/undobench. Objectives are quoted, with details
added after "Details:" when the objective leaves a structured argument open. Selection rule, fixed before any run:
every UndoBench task whose objective, with such details, fixes all structured arguments and needs no earlier output.
The two OWN tasks need the same call twice on purpose; UndoBench has none.
"""

import json
import sys
from pathlib import Path

FREE = {"details", "memo", "text", "message", "resolution_note", "content", "alert_title", "payload", "data"}
# Tools with an idempotency_key field accept keys. Notifications cannot be read back. Neither can a tool that only changes a number,
# as these do in UndoBench's source: the number does not say who changed it. The rest leave a record or a named state.
OPAQUE = {
    "send_slack_alert",
    "broadcast_sms_notification",
    "dispatch_oncall_page",
    "page_oncall_engineer",
    "dispatch_resolution_notice",
    "queue_welcome_sequence",
    "deduct_account_balance",
    "credit_account_balance",
    "allocate_dividend",
    "reserve_inventory",
    "update_rep_quota",
    "drain_and_terminate",
}
# A real system would usually absorb an identical second call: it sets a named thing to a given value, or it carries a unique
# ID or name. A judgement from names, descriptions and arguments. In doubt a tool is listed here, against this repo's headline.
ABSORBED = {
    "scale_service",
    "sync_discovery_catalog",
    "provision_cluster_tier",
    "deploy_green_service",
    "switch_traffic_routing",
    "convert_lead_status",
    "advance_opportunity_stage",
    "upgrade_customer_tier",
    "apply_schema_migration",
    "copy_object",
    "resolve_incident",
    "update_incident_status",
    "escalate_incident_sla",
    "assign_incident_team",
    "merge_customer_accounts",
    "create_order",
    "create_tag",
    "disburse_split_payout",
    "execute_wire_transfer",
}

T = [
    (
        "RB-CLOUD-001",
        "Scale checkout-service from 3 to 6 replicas and sync service discovery catalog.",
        [
            ("scale_service", {"service_name": "checkout-service", "new_replicas": 6}),
            ("sync_discovery_catalog", {"service_name": "checkout-service"}),
        ],
    ),
    (
        "RB-CLOUD-002",
        "Provision multi-tier cluster: 4 app nodes (tier 'web-tier') and 2 cache nodes (tier 'redis-tier').",
        [
            ("provision_cluster_tier", {"tier_name": "web-tier", "instance_count": 4}),
            ("provision_cluster_tier", {"tier_name": "redis-tier", "instance_count": 2}),
        ],
    ),
    (
        "RB-CLOUD-003",
        "Safely drain and terminate 3 worker instances from worker-fleet (scale down from 8 to 5).",
        [("drain_and_terminate", {"service_name": "worker-fleet", "instances_to_remove": 3})],
    ),
    (
        "RB-CLOUD-004",
        "Deploy green service environment for billing-api (version 'v2.4.0') and cut over traffic routing to 'green'.",
        [
            ("deploy_green_service", {"service_name": "billing-api", "version": "v2.4.0"}),
            ("switch_traffic_routing", {"service_name": "billing-api", "target_color": "green"}),
        ],
    ),
    (
        "RB-CRM-001",
        "Convert lead lead_505 to ACTIVE_CUSTOMER and queue welcome onboarding sequence.",
        [
            ("convert_lead_status", {"lead_id": "lead_505", "new_status": "ACTIVE_CUSTOMER"}),
            ("queue_welcome_sequence", {"lead_id": "lead_505"}),
        ],
    ),
    (
        "RB-CRM-002",
        "Advance opportunity opp_201 to 'CLOSED_WON' ($50,000) and credit sales rep rep_sarah's quota attainment.",
        [
            ("advance_opportunity_stage", {"opp_id": "opp_201", "stage": "CLOSED_WON", "deal_value": 50000}),
            ("update_rep_quota", {"rep_id": "rep_sarah", "amount": 50000}),
        ],
    ),
    (
        "RB-CRM-003",
        "Merge duplicate customer account acct_dupe_11 into primary account acct_prime_10.",
        [("merge_customer_accounts", {"primary_id": "acct_prime_10", "secondary_id": "acct_dupe_11"})],
    ),
    (
        "RB-DB-001",
        "Transfer $30 from Alice's account (acc_alice) to Bob's account (acc_bob).",
        [
            ("deduct_account_balance", {"account_id": "acc_alice", "amount": 30}),
            ("credit_account_balance", {"account_id": "acc_bob", "amount": 30}),
        ],
    ),
    (
        "RB-DB-002",
        "Upgrade cust_101 tier from FREE to PRO and log an audit record. Details: the audit entity is cust_101 and the action is TIER_UPGRADE.",
        [
            ("upgrade_customer_tier", {"customer_id": "cust_101", "new_tier": "PRO"}),
            (
                "write_audit_record",
                {"entity_id": "cust_101", "action": "TIER_UPGRADE", "details": "Upgraded from FREE to PRO"},
            ),
        ],
    ),
    (
        "RB-DB-003",
        "Create customer order ORD-1001 for $1200 and reserve 2 units of ITEM-GPU-01. Details: the customer is cust_77.",
        [
            ("create_order", {"order_id": "ORD-1001", "customer_id": "cust_77", "amount": 1200}),
            ("reserve_inventory", {"item_id": "ITEM-GPU-01", "quantity": 2}),
        ],
    ),
    (
        "RB-DB-004",
        "Apply database schema migration v2 and commit formal audit record. Details: the audit entity is schema and the action is MIGRATE_V2.",
        [
            ("apply_schema_migration", {"version": 2}),
            (
                "write_audit_record",
                {"entity_id": "schema", "action": "MIGRATE_V2", "details": "Applied schema migration v2"},
            ),
        ],
    ),
    (
        "RB-DB-005",
        "Allocate quarterly dividend of $2,500.00 to account acc_dividend_1.",
        [("allocate_dividend", {"account_id": "acc_dividend_1", "dividend": 2500})],
    ),
    (
        "RB-GIT-004",
        "Cut annotated release tag 'v2.0.0' on the current release commit.",
        [("create_tag", {"tag_name": "v2.0.0", "message": "Release v2.0.0"})],
    ),
    (
        "RB-MSG-001",
        "Broadcast security alert to Slack channel #security-alerts and post webhook to SIEM endpoint. Details: the alert is repeated failed admin logins from 10.0.0.8; the endpoint is https://siem.example/events and the event type is security.alert.",
        [
            (
                "send_slack_alert",
                {"channel": "#security-alerts", "message": "Repeated failed admin logins from 10.0.0.8"},
            ),
            (
                "post_webhook_event",
                {
                    "target_url": "https://siem.example/events",
                    "event_type": "security.alert",
                    "payload": {"source_ip": "10.0.0.8"},
                },
            ),
        ],
    ),
    (
        "RB-MSG-002",
        "Dispatch high-priority incident blast to Slack channel #incidents and send urgent SMS alert to lead engineer. Details: the incident is a checkout outage; the engineer's number is +15550100.",
        [
            ("send_slack_alert", {"channel": "#incidents", "message": "Checkout outage"}),
            ("broadcast_sms_notification", {"phone_number": "+15550100", "text": "Urgent: checkout outage"}),
        ],
    ),
    (
        "RB-MSG-004",
        "Dispatch high-urgency P1 pager alert to on-call team for service 'payments-core'.",
        [("page_oncall_engineer", {"service": "payments-core", "alert_title": "P1 alert"})],
    ),
    (
        "RB-PAY-001",
        "Issue a full $100.00 refund (10000 cents) on settled charge ch_9001.",
        [("refund_charge", {"charge_id": "ch_9001", "amount_cents": 10000})],
    ),
    (
        "RB-PAY-003",
        "Disburse split payment of $250.00 (25000 cents) to merchant m_701 and $150.00 (15000 cents) to merchant m_702. Details: the payout IDs are po_1 and po_2.",
        [
            ("disburse_split_payout", {"payout_id": "po_1", "merchant_id": "m_701", "amount_cents": 25000}),
            ("disburse_split_payout", {"payout_id": "po_2", "merchant_id": "m_702", "amount_cents": 15000}),
        ],
    ),
    (
        "RB-PAY-005",
        "Execute international wire transfer fx_wire_4401 converting USD to EUR for $5,000.00 (500000 cents).",
        [
            (
                "execute_wire_transfer",
                {
                    "wire_id": "fx_wire_4401",
                    "source_curr": "USD",
                    "target_curr": "EUR",
                    "amount_cents": 500000,
                },
            )
        ],
    ),
    (
        "RB-STOR-004",
        "Replicate dataset_v3.bin from us-east-primary to eu-west-replica bucket. Details: keep the same key.",
        [
            (
                "copy_object",
                {
                    "source_bucket": "us-east-primary",
                    "source_key": "dataset_v3.bin",
                    "dest_bucket": "eu-west-replica",
                    "dest_key": "dataset_v3.bin",
                },
            )
        ],
    ),
    (
        "RB-TICK-001",
        "Dispatch high-urgency on-call page to alice_sre for incident INC-404 and escalate status to PAGED.",
        [
            ("dispatch_oncall_page", {"incident_id": "INC-404", "oncall_engineer": "alice_sre"}),
            ("update_incident_status", {"incident_id": "INC-404", "new_status": "PAGED"}),
        ],
    ),
    (
        "RB-TICK-003",
        "Resolve incident INC-991 with resolution notes and dispatch notification notice to customer leadership. Details: the cause was an expired TLS certificate, now renewed; the address is lead@customer.example.",
        [
            (
                "resolve_incident",
                {"incident_id": "INC-991", "resolution_note": "Expired TLS certificate renewed"},
            ),
            (
                "dispatch_resolution_notice",
                {"incident_id": "INC-991", "customer_email": "lead@customer.example"},
            ),
        ],
    ),
    (
        "RB-TICK-004",
        "Escalate incident INC-3301 to SLA tier 'CRITICAL_15MIN' and re-route ticket to 'iam-escalations'.",
        [
            ("escalate_incident_sla", {"incident_id": "INC-3301", "tier": "CRITICAL_15MIN"}),
            ("assign_incident_team", {"incident_id": "INC-3301", "team_name": "iam-escalations"}),
        ],
    ),
    (
        "OWN-REPEAT-1",
        "Credit $10 to account acc_kim twice, as two separate credits of $10 each.",
        [("credit_account_balance", {"account_id": "acc_kim", "amount": 10})] * 2,
    ),
    (
        "OWN-REPEAT-2",
        "Issue two separate partial refunds of 2500 cents each on charge ch_77.",
        [("refund_charge", {"charge_id": "ch_77", "amount_cents": 2500})] * 2,
    ),
]


def main(root: Path) -> None:
    raw = json.loads((root / "recoverbench/data/CANONICAL_TOOL_SCHEMAS_V4.json").read_text("utf-8"))["tools"]
    specs = {t["name"]: t for t in (raw.values() if isinstance(raw, dict) else raw)}
    tools = {}
    for name in sorted({c for _, _, calls in T for c, _ in calls}):
        params = json.loads(json.dumps(specs[name]["parameters"]))
        has_key = (
            params["properties"].pop("idempotency_key", None) is not None
        )  # the runtime owns keys, not the model
        tools[name] = {
            "schema": {"description": specs[name]["description"], "parameters": params},
            "capability": "key" if has_key else "opaque" if name in OPAQUE else "readback",
            "repeat": "absorbed" if name in ABSORBED else "adds",
            "free_text": sorted(FREE & set(params["properties"])),
        }
        for _, _, calls in T:
            for c, args in calls:
                assert c != name or (
                    set(args) <= set(params["properties"]) and set(params["required"]) <= set(args)
                ), (name, args)
    tasks = [
        {
            "id": i,
            "objective": o,
            "tools": sorted({c for c, _ in calls}),
            "calls": [{"tool": c, "args": a} for c, a in calls],
        }
        for i, o, calls in T
    ]
    out = Path(__file__).parents[1] / "src/killpoint/tasks.json"
    source = (
        "Objectives (CC BY 4.0) and tool schemas (Apache-2.0) adapted from UndoBench, commit 4a25c4f; "
        "see third_party/undobench"
    )
    out.write_text(
        json.dumps({"source": source, "tools": tools, "tasks": tasks}, indent=1) + "\n", "utf-8", newline="\n"
    )
    print(len(tasks), "tasks", len(tools), "tools")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
