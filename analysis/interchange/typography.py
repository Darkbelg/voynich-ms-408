"""Use the study font for runs of dictionary signs in the two published pages."""
import csv
import re
from pathlib import Path
from markdown_it import MarkdownIt

guide = Path(__file__).resolve().parents[1] / 'dictionary/10-review/visual/reader-guide'
with (guide / 'definitions.tsv').open() as f:
    keys = ''.join(d['symbol'] for d in csv.DictReader(f, delimiter='\t'))
forms = re.compile('[' + re.escape(keys + '◬₁₂') + ']+')

md = MarkdownIt('commonmark', {'html': True}).enable('table')

def render_forms(renderer, tokens, idx, options, env):
    # Shape each run together so that the tip modifies its preceding sign.
    text = renderer.text(tokens, idx, options, env)
    return forms.sub(r'<span class="forms">\g<0></span>', text)

md.add_render_rule('text', render_forms)
