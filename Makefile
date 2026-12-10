check:
	node scripts/check.mjs
	node scripts/check.mjs --selftest

refs:
	node scripts/check.mjs --write

.PHONY: check refs
