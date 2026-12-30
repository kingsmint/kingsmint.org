// The tabs over the calculator of the main page. Each is a link to the page of its question, which is what it opens without scripts.
const tabs = [...document.querySelectorAll('.tabs a')], panel = document.getElementById('calculator');

function choose(tab) {
  for (const t of tabs) {
    t.setAttribute('aria-selected', t === tab);
    t.tabIndex = t === tab ? 0 : -1;
  }
  panel.setAttribute('aria-labelledby', tab.id);
  panel.querySelector('h3').textContent = tab.dataset.title;
  panel.querySelector('kingsmint-horizon').setAttribute('question', tab.dataset.question);
  panel.querySelector('a').href = tab.href;
}

tabs[0].parentElement.setAttribute('role', 'tablist');
panel.setAttribute('role', 'tabpanel');
for (const [i, tab] of tabs.entries()) {
  tab.setAttribute('role', 'tab');
  tab.setAttribute('aria-controls', panel.id);
  tab.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    choose(tab);
  });
  tab.addEventListener('keydown', e => {
    const step = { ArrowRight: 1, ArrowLeft: -1, ' ': 0 }[e.key];
    if (step === undefined) return;
    e.preventDefault();
    const next = tabs[(i + step + tabs.length) % tabs.length];
    choose(next);
    next.focus();
  });
}
choose(tabs[0]);
