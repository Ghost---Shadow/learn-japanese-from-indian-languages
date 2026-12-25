import 'instant.page';
import { Document } from 'flexsearch';
import { docs } from '@params';

document.getElementById('mode').addEventListener('click', () => {
  const dark = document.body.classList.toggle('dark');
  document.documentElement.dataset.bsTheme = dark ? 'dark' : 'light';
  localStorage.setItem('theme', dark ? 'dark' : 'light');
});

const input = document.getElementById('userinput');
const suggestions = document.getElementById('suggestions');

const index = new Document({
  tokenize: 'forward',
  document: { id: 'id', index: ['title', 'description', 'content'] },
});
docs.forEach((doc, id) => index.add({ id, ...doc }));

function createSuggestion({ href, title, description }) {
  const entry = document.createElement('div');
  const link = document.createElement('a');
  link.href = href;
  for (const text of [title, description]) {
    const span = document.createElement('span');
    span.textContent = text;
    link.append(span);
  }
  entry.append(link);
  return entry;
}

function showResults() {
  const matches = index.search(input.value, { limit: 5 }).flatMap((field) => field.result);
  const ids = [...new Set(matches)].slice(0, 5);
  suggestions.replaceChildren(...ids.map((id) => createSuggestion(docs[id])));
  suggestions.classList.toggle('d-none', ids.length === 0);
}

input.addEventListener('input', showResults);
input.addEventListener('focus', showResults);
input.form.addEventListener('submit', (event) => event.preventDefault());

document.addEventListener('click', (event) => {
  if (event.target !== input && !suggestions.contains(event.target)) {
    suggestions.classList.add('d-none');
  }
});

document.addEventListener('keydown', (event) => {
  if (event.key === '/' && document.activeElement !== input) {
    event.preventDefault();
    input.focus();
    return;
  }

  if (event.key === 'Escape') {
    input.blur();
    suggestions.classList.add('d-none');
    return;
  }

  if (event.key !== 'ArrowUp' && event.key !== 'ArrowDown') return;

  const links = [...suggestions.querySelectorAll('a')];
  const inSearch = document.activeElement === input || links.includes(document.activeElement);
  if (!inSearch || links.length === 0) return;

  event.preventDefault();
  const current = links.indexOf(document.activeElement);
  const step = event.key === 'ArrowDown' ? 1 : -1;
  const next = Math.min(Math.max(current + step, 0), links.length - 1);
  links[next].focus();
});
