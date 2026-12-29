"""Settings for the sequential Craftland match run.

Fill map2 through map20 with the map codes you want to use. Empty entries
reuse map1 so the default setup can still complete a 20-match run.
"""

map1 = "EA7D21BD3BEE92247092798E71987D06K655"
map2 = "CBD548C0B4C74ABB022630D32731F98DK655"
map3 = "7EF57A7B4F8550D3A74FB9E79FD4937FK655"
map4 = "8025903119FDD74DD7978F870A8E52EEK655"
map5 = "6AF607FF624DACCFC419FFE0F14EBDD4K655"
map6 = "12B2F8737B69550E2C62FB03B5DB60E1K655"
map7 = "0A07DCA9BF41AF6F859B3A01BC43D36CK655"
map8 = "909B3548E6E4FBDCBA7B9FD2228DD112K655"
map9 = "0402948B331A38F542DF372D13B62713K655"
map10 = "F3A2ABF05546059E2DBC83A468C0CAD2K655"
map11 = "464FA58723F51E80EAA259391K675"
map12 = "9A882B03B35E14585D77905C2FK675"
map13 = "23266187DBAC9C9DFBB38A15AK366"
map14 = "19202C75EB7E17B7421F2F9B1BK366"
map15 = "33C67699B2BC4A1B0BA6BCE0C0K675"
map16 = "FF19D982984EEA6956E0B9CA04K543"
map17 = "6F87C186ED512771AA37D7893543"
map18 = "DA0EF9740609CBB9FFD0AE8B2AK980"
map19 = "A606A97CDBD1B4B70FBA1FB9E6K543"
map20 = "79E564DBE9F9088BBBB8D4E4D05K543"

TOTAL_MATCHES = 20
MAP_CODES = tuple(
    value.strip()
    for value in (
        map1, map2, map3, map4, map5, map6, map7, map8, map9, map10,
        map11, map12, map13, map14, map15, map16, map17, map18, map19, map20,
    )
)


def map_code_for_match(match_number: int) -> str:
    """Return the configured map code for a 1-based match number."""
    if not 1 <= match_number <= TOTAL_MATCHES:
        raise ValueError(f"match_number must be between 1 and {TOTAL_MATCHES}")
    return MAP_CODES[match_number - 1] or MAP_CODES[0]
