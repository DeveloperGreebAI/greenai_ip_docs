import sys, os, fitz

pdf, out = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(out, 'figs'), exist_ok=True)
doc = fitz.open(pdf)
with open(os.path.join(out, 'drawings.md'), 'w', encoding='utf-8') as f:
    f.write('# Drawings (extracted from Concept_A_Drawings_Figures_1_to_15.pdf)\n\n')
    for i, page in enumerate(doc, 1):
        f.write('## PDF page %d\n\n' % i)
        f.write(page.get_text().strip() + '\n\n')
        page.get_pixmap(dpi=110).save(os.path.join(out, 'figs', 'page_%02d.png' % i))
print('pages', len(doc))
