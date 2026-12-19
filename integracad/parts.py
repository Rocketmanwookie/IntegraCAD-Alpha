"""One physical-parts classification shared by native and drawing BOMs."""
PHYSICAL_KINDS = frozenset({
    'CI_Panel','CI_Backplate','CI_DINRail','CI_WireDuct','CI_TerminalStrip',
    'CI_Device','CI_SiemensS71200','CI_Fastener','CI_SafetyDevice','CI_Wire','CI_Cable',
    'device','panel','rail','din_rail','terminal_strip','hardware','cpu','module','wire','cable',
})


def bom_candidates(records):
    return [r for r in records if r['kind'] in PHYSICAL_KINDS
            and r['properties'].get('include_in_bom') is not False]
