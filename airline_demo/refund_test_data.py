"""Refund examples used by gold_verification_airline."""


def refund_event(event_id, version, status, at, amount="5000.00"):
    return {
        "schema_version": 1,
        "source_system": "payment_system",
        "event_id": event_id,
        "entity_type": "refund",
        "entity_id": "REF001",
        "entity_version": version,
        "effective_at": at,
        "emitted_at": at,
        "payload": {
            "refund_id": "REF001",
            "payment_id": "PAY002",
            "booking_segment_id": "BS002",
            "disruption_id": "C001",
            "amount": amount,
            "currency": "INR",
            "status": status,
        },
    }


request = refund_event("EVT_REF001_V1", 1, "REQUESTED", "2026-11-14T09:05:00Z")
completion = refund_event("EVT_REF001_V2", 2, "COMPLETED", "2026-11-14T09:30:00Z")

# Same refund and version, different amount and event ID.
version_conflict = refund_event(
    "EVT_REF001_V2_B", 2, "COMPLETED", "2026-11-14T09:30:00Z", "4500.00"
)

# Same event ID as `completion`, different version and amount.
event_id_conflict = refund_event(
    "EVT_REF001_V2", 3, "COMPLETED", "2026-11-14T09:30:00Z", "4500.00"
)