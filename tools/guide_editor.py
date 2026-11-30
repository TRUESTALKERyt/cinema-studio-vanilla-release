"""Build an in-browser editor for a guide: the rendered page is contenteditable, Save turns it back into Markdown.

python -I tools/guide_editor.py docs/guide_ru.md docs/_build/editor_ru.html

Saving uses the File System Access API (Edge/Chrome): the first save asks for the .md file to write,
later saves write to it directly. If the API is missing, the Markdown is downloaded instead.
"""
import html
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guide_html  # noqa: E402

JS = r"""
const MD_NAME = %(name)s;
let handle = null;

function inl(node) {
  let s = '';
  node.childNodes.forEach(n => {
    if (n.nodeType === 3) { s += n.textContent.replace(/\s+/g, ' '); return; }
    const t = n.tagName;
    if (t === 'STRONG' || t === 'B') s += '**' + inl(n).trim() + '**';
    else if (t === 'CODE') s += '`' + n.textContent + '`';
    else if (t === 'A') s += '[' + inl(n) + '](' + unlink(n.getAttribute('href')) + ')';
    else if (t === 'IMG') s += '![' + (n.getAttribute('alt') || '') + '](' + unimg(n.getAttribute('src')) + ')';
    else if (t === 'BR') s += '\n';
    else s += inl(n);
  });
  return s;
}
function unimg(src) { return src.replace(/^(\.\.\/)+/, ''); }
function unlink(href) {
  if (href === 'https://github.com/TRUESTALKERyt/cinema-studio-release#readme') return '../README.md';
  return href.replace(/^(guide_\w+)\.html$/, '$1.md');
}
function cell(td) { return inl(td).replace(/\n/g, ' ').replace(/\|/g, '\\|').trim(); }

function toMd(root) {
  const out = [];
  root.childNodes.forEach(n => {
    if (n.nodeType === 3) { if (n.textContent.trim()) out.push(n.textContent.trim()); return; }
    const t = n.tagName;
    if (/^H[1-3]$/.test(t)) out.push('#'.repeat(+t[1]) + ' ' + inl(n).trim());
    else if (t === 'P' || t === 'DIV') { const s = inl(n).trim(); if (s) out.push(s); }
    else if (t === 'HR') out.push('---');
    else if (t === 'BLOCKQUOTE') out.push('> ' + inl(n).trim().replace(/\n/g, ' '));
    else if (t === 'UL' || t === 'OL') {
      const items = [];
      [...n.children].forEach((li, i) => {
        const parts = inl(li).split('\n').map(x => x.trim()).filter(Boolean);
        const mark = t === 'OL' ? (i + 1) + '. ' : '- ';
        let s = mark + (parts.shift() || '');
        parts.forEach(p => { s += '\n\n   ' + p + '\n'; });
        items.push(s);
      });
      out.push(items.join('\n'));
    }
    else if (t === 'TABLE') {
      const rows = [...n.querySelectorAll('tr')].map(tr => '| ' + [...tr.children].map(cell).join(' | ') + ' |');
      const ncol = n.querySelector('tr').children.length;
      rows.splice(1, 0, '|' + '---|'.repeat(ncol));
      out.push(rows.join('\n'));
    }
    else if (t === 'IMG') out.push(inl({childNodes: [n]}));
    else { const s = inl(n).trim(); if (s) out.push(s); }
  });
  return out.join('\n\n').replace(/\n{3,}/g, '\n\n') + '\n';
}

async function save() {
  const md = toMd(document.querySelector('main'));
  const st = document.getElementById('st');
  try {
    if (window.showSaveFilePicker) {
      if (!handle) handle = await window.showSaveFilePicker({ suggestedName: MD_NAME, types: [{ description: 'Markdown', accept: { 'text/markdown': ['.md'] } }] });
      const w = await handle.createWritable();
      await w.write(md); await w.close();
      st.textContent = 'Сохранено в ' + handle.name + ' · ' + new Date().toLocaleTimeString();
    } else {
      const a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([md], { type: 'text/markdown' }));
      a.download = MD_NAME; a.click();
      st.textContent = 'Скачан ' + MD_NAME + ' (папка «Загрузки»)';
    }
    dirty = false;
  } catch (e) { st.textContent = 'Не сохранено: ' + e.message; }
}
let dirty = false;
document.querySelector('main').addEventListener('input', () => { dirty = true; document.getElementById('st').textContent = 'Есть несохранённые правки'; });
window.addEventListener('beforeunload', e => { if (dirty) { e.preventDefault(); e.returnValue = ''; } });
document.addEventListener('keydown', e => {
  if (e.ctrlKey && e.key.toLowerCase() === 's') { e.preventDefault(); save(); }
  if (e.ctrlKey && e.key.toLowerCase() === 'b') { e.preventDefault(); document.execCommand('bold'); }
});
document.getElementById('save').onclick = save;
document.getElementById('bold').onclick = () => document.execCommand('bold');
"""

BAR = """
<div id="bar">
  <button id="save">💾 Сохранить (Ctrl+S)</button>
  <button id="bold"><b>Ж</b> Жирный (Ctrl+B)</button>
  <span id="st">Кликни в любой текст и правь. Enter — новый абзац, в списке — новый пункт.</span>
</div>
"""

EXTRA_CSS = """
#bar { position: sticky; top: 0; z-index: 9; display: flex; gap: 10px; align-items: center; flex-wrap: wrap;
       padding: 10px 16px; background: #1d1d1b; color: #eee; font: 14px "Segoe UI", sans-serif; }
#bar button { font: inherit; padding: 6px 12px; border: 0; border-radius: 6px; cursor: pointer; background: #f2a65a; color: #1d1d1b; }
#bar button#bold { background: #3a3936; color: #eee; }
#st { color: #bbb; }
main[contenteditable] { outline: none; }
main[contenteditable] :focus { outline: none; }
main p:hover, main li:hover, main td:hover { background: #fff8ec; }
"""


def main():
    src, dst = sys.argv[1], sys.argv[2]
    md = io.open(src, encoding="utf-8").read()
    rel = os.path.relpath(os.path.dirname(os.path.abspath(src)), os.path.dirname(os.path.abspath(dst)))
    prefix = "" if rel == "." else rel.replace(os.sep, "/") + "/"
    body = guide_html.fix_links(guide_html.render(md), prefix)
    name = os.path.basename(src)
    page = ('<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            "<title>Редактор: %s</title><style>%s%s</style></head><body>%s<main contenteditable=\"true\" spellcheck=\"true\">%s</main>"
            "<script>%s</script></body></html>") % (html.escape(name), guide_html.CSS, EXTRA_CSS, BAR, body, JS % {"name": '"%s"' % name})
    os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
    io.open(dst, "w", encoding="utf-8").write(page)
    print("ok", dst)


if __name__ == "__main__":
    main()
