"""Build the guess dictionary (data/dictionary/words.txt) from SCOWL word lists.

Source: npm package `wordlist-english` (SCOWL by Kevin Atkinson; licence in
data/dictionary/LICENSE-SCOWL.txt). We keep the common tiers only (size 50 and
below, English + American spellings): everyday words with plurals and verb
forms, no proper names, abbreviations or obscure entries.

    npm pack wordlist-english && tar xzf wordlist-english-*.tgz
    python3 tools/build_dictionary.py path/to/package

Edit data/dictionary/allow.txt and deny.txt for one-off fixes rather than
changing the generated file.
"""
import json, re, sys, os

MAX_LEVEL = 50
LEVELS = [10, 20, 35, 40, 50, 55, 60, 70]
MIN_LEN, MAX_LEN = 5, 7

pkg = sys.argv[1] if len(sys.argv) > 1 else 'node_modules/wordlist-english'
words = set()
for lvl in LEVELS:
    if lvl > MAX_LEVEL:
        break
    for variant in ('english', 'american'):
        for w in json.load(open(os.path.join(pkg, f'{variant}-words-{lvl}.json'))):
            if re.fullmatch(r'[a-z]+', w) and MIN_LEN <= len(w) <= MAX_LEN:
                words.add(w.upper())

out = 'data/dictionary/words.txt'
with open(out, 'w') as f:
    f.write('\n'.join(sorted(words)) + '\n')
print(f'{out}: {len(words)} words ({MIN_LEN}-{MAX_LEN} letters, SCOWL <= {MAX_LEVEL})')
