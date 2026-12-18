"""Build one Google Docs `update_doc` call that adds a batch's findings to the review doc.

Usage:  py -I gdoc_add_entries.py DOC.json NEW.json --batches-done N --date "19 December 2026" > update.json
  DOC.json  the full `read_doc` result for doc 1vyupQO24zcRuSJVuFVdj1AEucBJRb10tVI41_c7bFxI, read right before.
  NEW.json  a JSON list. Each item is either
     a new entry (same fields as the artifact JSON, plus "kind": "nf" or "vi"):
       {"kind","id","theme","severity","page","para","line","section","category"(vi),
        "docSays","codeReality","why","suggestion","related":[..],"alsoAt":[..]}
     or a line added to an existing entry (cross-reference, merge note):
       {"kind":"nf","xr":"NF-001","label":"Also described at","text":"Page 45, Claim 1"}
Output: {"requests": [...], "writeControl": {"requiredRevisionId": ...}} for update_doc.
Tab 1 (t.0) holds NF, Tab 2 (t.7pba3jbh1toy) holds VI. Only standard library is used.
"""
import argparse, json, sys

TAB = {'nf': 't.0', 'vi': 't.7pba3jbh1toy'}
EMPTY = 'No findings yet.'
u16 = lambda s: len(s.encode('utf-16-le')) // 2


def paragraphs(doc, tab_id):
    for t in doc['tabs']:
        if t['tabProperties']['tabId'] == tab_id:
            out = []
            for el in t['documentTab']['body']['content']:
                if 'paragraph' in el:
                    p = el['paragraph']
                    text = ''.join(e.get('textRun', {}).get('content', '') for e in p['elements'])
                    out.append(dict(s=el['startIndex'], e=el['endIndex'], text=text.rstrip('\n'),
                                    style=p['paragraphStyle'].get('namedStyleType', 'NORMAL_TEXT'),
                                    bullet='bullet' in p))
            return out
    sys.exit(f'tab {tab_id} not found in DOC.json')


def entry_lines(e, kind):
    loc = ', '.join(x for x in [f"Page {e['page']}" if e.get('page') else '', e.get('para', ''),
                                f"Line {e['line']}" if e.get('line') else ''] if x)
    head = ' · '.join(x for x in [e['id'], e['severity'], loc] if x)
    rows = [('Section', e.get('section')), ('Category', e.get('category') if kind == 'vi' else None),
            ('Doc says', e.get('docSays')), ('Code reality', e.get('codeReality')),
            ('Why it matters', e.get('why')), ('Suggested change', e.get('suggestion')),
            ('Related', '; '.join(e.get('related') or [])), ('Also described at', '; '.join(e.get('alsoAt') or []))]
    return head, [(k, v) for k, v in rows if v]


def block(entries, kind, start, tab, split_from_bullet):
    """Text for consecutive entries starting at index `start`, plus the style requests for it.
    split_from_bullet: the new paragraphs were split from a bulleted paragraph, so headings inherit a bullet."""
    lines, reqs, i = [], [], start
    spans = []  # (kind, s, e, label_len)
    for e in entries:
        head, rows = entry_lines(e, kind)
        lines.append(head); spans.append(('h', i, i + u16(head) + 1, 0)); i += u16(head) + 1
        for n, (k, v) in enumerate(rows):
            t = f'{k}: {v}'
            lines.append(t); spans.append(('b' if n < len(rows) - 1 else 'last', i, i + u16(t) + 1, u16(k) + 1))
            i += u16(t) + 1
    text = '\n'.join(lines)
    r = lambda s, e: {'startIndex': s, 'endIndex': e, 'tabId': tab}
    reqs.append({'updateTextStyle': {'range': r(start, i - 1), 'textStyle': {}, 'fields': 'bold,italic,foregroundColor'}})
    for k, s, e, lab in spans:
        style = 'HEADING_3' if k == 'h' else 'NORMAL_TEXT'
        reqs.append({'updateParagraphStyle': {'range': r(s, e), 'paragraphStyle': {'namedStyleType': style}, 'fields': 'namedStyleType'}})
        if k == 'h':
            reqs.append({'updateParagraphStyle': {'range': r(s, e), 'paragraphStyle': {}, 'fields': 'spaceAbove,spaceBelow'}})
    # bullets per entry, then label bold and spacing
    groups, cur = [], []
    for sp in spans:
        if sp[0] == 'h':
            cur = []; groups.append(cur)
        else:
            cur.append(sp)
    for k, s, e, lab in spans:
        if k == 'h' and split_from_bullet:
            reqs.append({'deleteParagraphBullets': {'range': r(s, e)}})
        if k == 'h':
            reqs.append({'updateParagraphStyle': {'range': r(s, e), 'paragraphStyle': {}, 'fields': 'indentStart,indentFirstLine'}})
    for g in groups:
        if g:
            reqs.append({'createParagraphBullets': {'range': r(g[0][1], g[-1][2]), 'bulletPreset': 'BULLET_DISC_CIRCLE_SQUARE'}})
    for k, s, e, lab in spans:
        if k == 'h':
            continue
        reqs.append({'updateTextStyle': {'range': r(s, s + lab), 'textStyle': {'bold': True}, 'fields': 'bold'}})
        sb = 8 if k == 'last' else 0
        reqs.append({'updateParagraphStyle': {'range': r(s, e), 'paragraphStyle': {'spaceAbove': {'magnitude': 0, 'unit': 'PT'}, 'spaceBelow': {'magnitude': sb, 'unit': 'PT'}}, 'fields': 'spaceAbove,spaceBelow'}})
    return text, reqs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('doc'); ap.add_argument('new')
    ap.add_argument('--batches-done', type=int, required=True); ap.add_argument('--date', required=True)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    doc = json.load(open(a.doc, encoding='utf-8'))
    doc = doc.get('content', doc)
    new = json.load(open(a.new, encoding='utf-8'))
    ops = []  # (tab, anchor, requests)
    for kind, tab in TAB.items():
        ps = paragraphs(doc, tab)
        heads = [n for n, p in enumerate(ps) if p['style'] == 'HEADING_2']
        def section(theme):
            for k, n in enumerate(heads):
                if ps[n]['text'] == theme:
                    end = heads[k + 1] if k + 1 < len(heads) else len(ps)
                    return ps[n + 1:end]
            sys.exit(f'theme heading not found in {kind} tab: {theme!r}')
        mine = [x for x in new if x['kind'] == kind]
        themes = []
        for x in mine:
            if 'xr' not in x and x['theme'] not in themes:
                themes.append(x['theme'])
        for th in themes:
            es = [x for x in mine if 'xr' not in x and x['theme'] == th]
            body = section(th)
            if body and body[0]['text'] == EMPTY:
                p = body[0]
                text, st = block(es, kind, p['s'], tab, False)
                reqs = [{'deleteContentRange': {'range': {'startIndex': p['s'], 'endIndex': p['e'] - 1, 'tabId': tab}}},
                        {'insertText': {'location': {'index': p['s'], 'tabId': tab}, 'text': text}}] + st
                ops.append((tab, p['s'], reqs))
            else:
                last = body[-1]
                text, st = block(es, kind, last['e'], tab, last['bullet'])
                reqs = [{'insertText': {'location': {'index': last['e'] - 1, 'tabId': tab}, 'text': '\n' + text}}] + st
                ops.append((tab, last['e'] - 1, reqs))
        for x in [x for x in mine if 'xr' in x]:
            n = next((n for n, p in enumerate(ps) if p['style'] == 'HEADING_3' and p['text'].startswith(x['xr'] + ' ·')), None)
            if n is None:
                sys.exit(f"entry {x['xr']} not found in {kind} tab")
            bl = []
            for p in ps[n + 1:]:
                if not p['bullet']:
                    break
                bl.append(p)
            same = next((p for p in bl if p['text'].startswith(x['label'] + ':')), None)
            if same:
                ops.append((tab, same['e'] - 1, [{'insertText': {'location': {'index': same['e'] - 1, 'tabId': tab}, 'text': '; ' + x['text']}}]))
            else:
                last = bl[-1]; t = f"{x['label']}: {x['text']}"; s = last['e']
                r = lambda a_, b_: {'startIndex': a_, 'endIndex': b_, 'tabId': tab}
                ops.append((tab, last['e'] - 1, [
                    {'insertText': {'location': {'index': last['e'] - 1, 'tabId': tab}, 'text': '\n' + t}},
                    {'updateTextStyle': {'range': r(s, s + u16(t)), 'textStyle': {}, 'fields': 'bold,italic,foregroundColor'}},
                    {'updateTextStyle': {'range': r(s, s + u16(x['label']) + 1), 'textStyle': {'bold': True}, 'fields': 'bold'}},
                    {'updateParagraphStyle': {'range': r(last['s'], last['e']), 'paragraphStyle': {'spaceBelow': {'magnitude': 0, 'unit': 'PT'}}, 'fields': 'spaceBelow'}},
                    {'updateParagraphStyle': {'range': r(s, s + u16(t) + 1), 'paragraphStyle': {'spaceBelow': {'magnitude': 8, 'unit': 'PT'}}, 'fields': 'spaceBelow'}}]))
    reqs = []
    for tab in TAB.values():  # highest position first, so earlier positions stay valid
        for _, _, r in sorted([o for o in ops if o[0] == tab], key=lambda o: -o[1]):
            reqs += r
    reqs.append({'replaceAllText': {'containsText': {'text': r'Progress: \d+ of 11 batches checked\. Last updated [^.]*\.', 'searchByRegex': True},
                                    'replaceText': f'Progress: {a.batches_done} of 11 batches checked. Last updated {a.date}.',
                                    'tabsCriteria': {'tabIds': list(TAB.values())}}})
    json.dump({'requests': reqs, 'writeControl': {'requiredRevisionId': doc['revisionId']}}, sys.stdout, ensure_ascii=False)


main()
