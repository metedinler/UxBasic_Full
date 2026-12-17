"""Check EVENT delivery and SLOT registration, replacement, enablement and dispatch."""
from pathlib import Path
import sys

from fixture_checks import execute, fixture_checks

SUITE = Path(__file__).resolve().parents[1] / "r2_call_context"
PROGRAMS = (
    "event_nested", "event_off", "event_pair",
    "event_payload", "slot_alias", "slot_case",
    "slot_direct", "slot_disabled", "slot_do",
    "slot_edges", "slot_else", "slot_if",
    "slot_independent", "slot_independent_replace", "slot_loop",
    "slot_radix", "slot_radix_replace", "slot_radix_toggle",
    "slot_replace", "slot_replace_off", "slot_replace_same",
    "slot_toggle", "slot_toggle_alias", "slot_toggle_rebind",
)
DIAGNOSTICS = {
    "neg_wrong_on": "unknown event target: ghost",
    "neg_wrong_off": "unknown event target: ghost",
    "neg_extra_event": "TRIGGER parametre sayisi uyusmuyor tick expected=1 actual=2",
    "neg_unknown_event": "TRIGGER hedefi bulunamadi: ghost",
    "../slot_contract/ambiguous_event": "ambiguous TRIGGER SLOT: DEMO",
    "../slot_contract/ambiguous_event_control": "ambiguous OFF SLOT: DEMO",
    "../slot_contract/fractional_id": "SLOT id must be a nonnegative integer literal",
    "../slot_contract/fractional_trigger": "TRIGGER SLOT id must be a nonnegative integer literal",
    "../slot_contract/missing_on": "ON SLOT not registered: GHOST",
    "../slot_contract/range_off": "OFF SLOT id outside 0..255",
    "../slot_contract/stale_alias": "TRIGGER SLOT not registered: ONCEKI",
    "../slot_contract/stale_target": "TRIGGER target replaced: ILK",
}


def checks(out, main):
    return fixture_checks(out, main, SUITE, PROGRAMS, DIAGNOSTICS, "EVENT")


if __name__ == "__main__":
    execute(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), SUITE, PROGRAMS, DIAGNOSTICS, "EVENT")
