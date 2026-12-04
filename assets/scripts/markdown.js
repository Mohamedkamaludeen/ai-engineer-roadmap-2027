/* Text rendering: escaping, a small Markdown subset, Python highlighting. */
'use strict';
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
/** One line of plain text in which only `code` is special. */
const inl = s => String(s ?? '').split(/(`[^`]+`)/).map(p => p.length > 2 && p[0] === '`' && p.endsWith('`') ? `<code>${esc(p.slice(1, -1))}</code>` : esc(p)).join('');
/** Inline Markdown with bold, italics and code. */
const inlMd = s => String(s ?? '').split(/(`[^`]+`)/).map(p => p.length > 2 && p[0] === '`' && p.endsWith('`') ? `<code>${esc(p.slice(1, -1))}</code>`
  : esc(p).replace(/\*\*(\S(?:.*?\S)?)\*\*/g, '<strong>$1</strong>').replace(/(^|[\s(])\*(\S(?:[^*]*?\S)?)\*(?=[\s).,:;!?]|$)/g, '$1<em>$2</em>')).join('');

const PY = /(#.*)|((?:[rbfRBF]{0,2})(?:"""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'))|\b(False|None|True|and|as|assert|async|await|break|case|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|in|is|lambda|match|nonlocal|not|or|pass|raise|return|try|while|with|yield)\b|\b(\d[\d_]*(?:\.\d+)?(?:e-?\d+)?)\b/g;
function python(code) {
  let out = '', last = 0;
  for (const m of code.matchAll(PY)) {
    out += esc(code.slice(last, m.index)) + `<span class="${m[1] ? 'c' : m[2] ? 's' : m[3] ? 'k' : 'n'}">${esc(m[0])}</span>`;
    last = m.index + m[0].length;
  }
  return out + esc(code.slice(last));
}
function codeBlock(code, lang) {
  const body = /^(py|python)$/.test(lang || '') ? python(code) : esc(code);
  return `<div class="code"><pre tabindex="0"><code>${body}</code></pre><button class="btn s" data-act="copy" type="button">Copy</button></div>`;
}

/** Block Markdown: headings, lists, tables, fences, paragraphs. `figures` replaces mermaid blocks in order. */
function md(text, figures = []) {
  const lines = String(text ?? '').split('\n'), out = [];
  let i = 0, fig = 0;
  const isList = l => /^\s*([-*]|\d+\.)\s+/.test(l);
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim()) { i++; continue; }
    const fence = /^(`{3,})(\w*)/.exec(line);
    if (fence) {
      const body = [];
      for (i++; i < lines.length && !lines[i].startsWith(fence[1]); i++) body.push(lines[i]);
      i++;
      if (fence[2] === 'mermaid') { if (figures[fig]) out.push(`<figure role="img" aria-label="Architecture diagram" tabindex="0">${figures[fig]}</figure>`); fig++; } else out.push(codeBlock(body.join('\n'), fence[2]));
      continue;
    }
    const head = /^(#{2,5})\s+(.*)/.exec(line);
    if (head) { const n = Math.min(head[1].length, 5); out.push(`<h${n}>${inlMd(head[2])}</h${n}>`); i++; continue; }
    if (line.startsWith('|') && /^\|[\s:|-]+\|$/.test(lines[i + 1] || '')) {
      const cells = l => l.trim().replace(/^\||\|$/g, '').split(/(?<!\\)\|/).map(c => c.trim());
      const header = cells(line), rows = [];
      for (i += 2; i < lines.length && lines[i].startsWith('|'); i++) rows.push(cells(lines[i]));
      out.push(`<div class="scroll"><table><thead><tr>${header.map(c => `<th>${inlMd(c)}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map(c => `<td>${inlMd(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`);
      continue;
    }
    if (isList(line)) {
      const ordered = /^\s*\d+\./.test(line), items = [];
      for (; i < lines.length && (isList(lines[i]) || (/^\s{2,}\S/.test(lines[i]) && items.length)); i++) { if (isList(lines[i])) items.push(lines[i].replace(/^\s*([-*]|\d+\.)\s+/, '')); else items[items.length - 1] += ' ' + lines[i].trim(); }
      out.push(`<${ordered ? 'ol' : 'ul'}>${items.map(t => `<li>${inlMd(t)}</li>`).join('')}</${ordered ? 'ol' : 'ul'}>`);
      continue;
    }
    const para = [line];
    for (i++; i < lines.length && lines[i].trim() && !/^(`{3,}|#{2,5}\s|\|)/.test(lines[i]) && !isList(lines[i]); i++) para.push(lines[i]);
    out.push(`<p>${inlMd(para.join(' '))}</p>`);
  }
  return out.join('');
}
